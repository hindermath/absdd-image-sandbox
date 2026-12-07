#Requires -Version 7.0
# Run in an ordinary Windows PowerShell 7 session. No real stop, trim, or elevation.
$ErrorActionPreference = 'Stop'
if (-not $IsWindows -or [Security.Principal.WindowsPrincipal]::new([Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    throw 'Run this test in a non-elevated Windows PowerShell 7 session.'
}
$maintenance = Split-Path -Parent $PSScriptRoot
$main = Join-Path $maintenance 'compress-wsl-vhdx.ps1'
$helper = Join-Path $maintenance 'start-wsl-after-compaction.ps1'

function wsl.exe {
    if ($global:VhdxTestMode -eq 'compact') {
        if ($args -notcontains 'is-active') { throw 'Unexpected direct WSL call in compaction test.' }
        $global:LASTEXITCODE = 0
        return
    }
    if ($args[0] -eq '--list') {
        $global:LASTEXITCODE = $global:VhdxTestCase.ListExit
        if ($global:VhdxTestCase.Running) { $global:VhdxTestCase.Running }
        return
    }
    if ($args -notcontains 'true') { throw 'Unexpected WSL call in recovery test.' }
    $global:VhdxTestCase.Starts++
    $global:LASTEXITCODE = if ($global:VhdxTestCase.Starts -eq 1) { $global:VhdxTestCase.FirstExit } else { $global:VhdxTestCase.RetryExit }
    if ($LASTEXITCODE) { $global:VhdxTestCase.Message }
}
function diskpart.exe { throw 'DiskPart is forbidden in this test.' }

function Invoke-FakeCommand([string]$File, [string[]]$Argv) {
    $s = $script:Case
    if ($Argv[0] -eq '--list') { return $s.Wsl -join "`n" }
    if ($Argv[0] -eq '--shutdown') {
        if ($s.Wsl.Count) { throw 'Global shutdown with an active distro.' }
        $s.Events.Add('shutdown')
        return
    }
    if ($File -eq 'podman.exe' -and $Argv[0] -eq 'machine') {
        switch ($Argv[1]) {
            'list' { return '[{"Name":"podman-machine-default","VMType":"wsl","Running":true}]' }
            'stop' { $s.Wsl = @($s.Wsl | Where-Object { $_ -ne 'podman-machine-default' }); $s.Events.Add('podman-stop'); return }
            'start' { $s.Wsl += 'podman-machine-default'; $s.Events.Add('podman-start'); return }
        }
    }
    if ($Argv[0] -eq 'system') { return '[{"Name":"podman-machine-default","IsMachine":true}]' }
    if ($Argv -contains 'cat') { return 'systemd' }
    if ($Argv -contains 'list-units') { return 'docker.service loaded active running Docker' }
    if ($Argv -contains 'df') { return "Type 1B-blocks`next4 4096" }
    if ($Argv -contains 'sha256sum') { return 'fixture checksum' }
    if ($Argv -contains 'pg_isready') { return }
    if ($Argv -contains 'ps' -and $Argv -contains 'comm=') { return }
    if ($Argv -contains 'ps') {
        if ($Argv -contains 'docker' -and $s.ContainerRunning) { return ('a' * 64) }
        return
    }
    if ($Argv -contains 'stop' -and $Argv -contains 'docker') { $s.ContainerRunning = $false; $s.Events.Add('container-stop'); return }
    if ($Argv -contains 'start' -and $Argv -contains 'docker') { $s.ContainerRunning = $true; $s.Events.Add('container-start'); return }
    if ($Argv -contains 'sh') { return 'no' }
    if ($Argv -contains 'test') { return }
    if ($Argv -contains '/usr/sbin/fstrim') { $s.Events.Add("trim:$($Argv[1])"); return }
    if ($Argv -contains 'sync') { return }
    if ($Argv -contains 'poweroff') { $s.Wsl = @($s.Wsl | Where-Object { $_ -ne 'TestLinux' }); $s.Events.Add('linux-stop'); return }
    if ($Argv -contains 'true') { if ('TestLinux' -notin $s.Wsl) { $s.Wsl += 'TestLinux' }; return }
    throw "Unknown mock command: $File $($Argv -join ' ')"
}

$files = @{ TestLinux=$main; 'podman-machine-default'=$helper }
$tokens = $null; $errors = $null
$ast = [System.Management.Automation.Language.Parser]::ParseFile($main,[ref]$tokens,[ref]$errors)
if ($errors) { throw ($errors | Out-String) }
$replacement = @{
    'Invoke-Checked' = 'function Invoke-Checked([string]$File, [string[]]$Argv) { Invoke-FakeCommand $File $Argv }'
    'Get-VhdxTarget' = 'function Get-VhdxTarget([string]$Name) { [pscustomobject]@{Name=$Name; Path=$files[$Name]; BeforeBytes=(Get-Item -LiteralPath $files[$Name]).Length; AfterBytes=$null; Capacity=$null; Hashes=$null} }'
    'Wait-Offline' = 'function Wait-Offline([object[]]$Targets) { if ($script:Case.Locked) { throw "Simulated VHDX lock" }; if (@($Targets | Where-Object Name -In $script:Case.Wsl).Count) { throw "Disk still attached" } }'
    'Invoke-Compaction' = 'function Invoke-Compaction([string[]]$Paths) { $script:Case.Events.Add("compact:$($Paths.Count)") }'
}
$source = $ast.Extent.Text
foreach ($node in ($ast.FindAll({param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst]},$false) | Sort-Object { $_.Extent.StartOffset } -Descending)) {
    if ($replacement.ContainsKey($node.Name)) {
        $source = $source.Remove($node.Extent.StartOffset,$node.Extent.EndOffset-$node.Extent.StartOffset).Insert($node.Extent.StartOffset,$replacement[$node.Name])
    }
}
$sim = [scriptblock]::Create($source.Replace('$PSScriptRoot', ("'" + $maintenance.Replace("'","''") + "'")))
$global:VhdxTestMode = 'compact'
function Test-Compaction([string]$Name, [hashtable]$Options, [string[]]$ExpectedEvents, [string]$ExpectedError, [string]$ExtraDistro, [switch]$Locked) {
    $wsl = @('TestLinux','podman-machine-default')
    if ($ExtraDistro) { $wsl += $ExtraDistro }
    $script:Case = @{ Wsl=$wsl; Events=[Collections.Generic.List[string]]::new(); ContainerRunning=$true; Locked=$Locked }
    $failure = $null
    try { $result = @(& $sim -DistributionName TestLinux @Options) } catch { $failure = $_.Exception.Message }
    if (($failure -and -not $ExpectedError) -or ($ExpectedError -and $failure -notlike "*$ExpectedError*")) { throw "${Name}: unexpected result: $failure" }
    if (($script:Case.Events -join '|') -cne ($ExpectedEvents -join '|') -or -not $script:Case.ContainerRunning -or 'TestLinux' -notin $script:Case.Wsl) {
        throw "${Name}: wrong operation order or state: $($script:Case.Events -join ', ')"
    }
    if ($ExpectedEvents -like 'compact:*' -and (-not $result.Count -or @($result | Where-Object RecoveryVerified -ne $true).Count)) { throw "${Name}: missing verification result" }
    "PASS: $Name"
}
Test-Compaction 'dry run does not mutate' @{WhatIf=$true; IncludePodmanVhdx=$true; AllWslShutdown=$true} @() '' ''
Test-Compaction 'include requires global scope' @{IncludePodmanVhdx=$true; AcknowledgeNoBackup=$true} @() 'require -AllWslShutdown' ''
Test-Compaction 'recovery requires global scope' @{RecoverVmcompute=$true; AcknowledgeNoBackup=$true} @() 'require -AllWslShutdown' ''
Test-Compaction 'no implicit backup acknowledgement' @{} @() 'AcknowledgeNoBackup' ''
Test-Compaction 'foreign distro blocks global shutdown' @{AllWslShutdown=$true; AcknowledgeNoBackup=$true} @() 'Other WSL distributions' 'OtherLinux'
$single = @('container-stop','trim:TestLinux','linux-stop')
Test-Compaction 'single distro' @{AcknowledgeNoBackup=$true} ($single + @('compact:1','container-start')) '' 'OtherLinux'
Test-Compaction 'locked VHDX restores without diskpart' @{AcknowledgeNoBackup=$true} ($single + @('container-start')) 'Simulated VHDX lock' '' -Locked
Test-Compaction 'two disks and graceful return' @{AllWslShutdown=$true; IncludePodmanVhdx=$true; AcknowledgeNoBackup=$true} @('container-stop','trim:TestLinux','trim:podman-machine-default','podman-stop','linux-stop','shutdown','compact:2','container-start','podman-start') '' ''

function Test-HcsDiag {
    $global:LASTEXITCODE = $global:VhdxTestCase.HcsExit
    if ($global:VhdxTestCase.Systems) { $global:VhdxTestCase.Systems }
}
function Get-Process {
    [CmdletBinding()]param([string]$Name)
    if ($Name -ne 'vmwp') { throw 'Unexpected process check.' }
    if ($global:VhdxTestCase.VmWorker) { [pscustomobject]@{Id=5678} }
}
function Get-Service {
    param([string]$Name)
    if ($Name -ne 'vmcompute') { throw 'Unexpected service check.' }
    $service = [pscustomobject]@{Status='Running'}
    $service | Add-Member ScriptMethod WaitForStatus { param($State,$Timeout) }
    $service
}
function Restart-Service {
    [CmdletBinding()]param([string]$Name)
    if ($Name -ne 'vmcompute') { throw 'Unexpected service restart.' }
    $global:VhdxTestCase.Restarts++
}
function Start-Process {
    param([string]$FilePath,[string]$Verb,[string]$WindowStyle,[string[]]$ArgumentList,[switch]$PassThru)
    $global:VhdxTestCase.Elevations++
    if ($Verb -ne 'RunAs' -or $WindowStyle -ne 'Hidden' -or -not $PassThru) { throw 'Unexpected elevated invocation.' }
    if ($global:VhdxTestMode -ne 'recover' -or $global:VhdxTestCase.CancelUac) { throw 'Simulated UAC refusal.' }
    $decoded = [Text.Encoding]::Unicode.GetString([Convert]::FromBase64String($ArgumentList[-1]))
    $actual = '& "$env:SystemRoot\System32\hcsdiag.exe" list'
    if (-not $decoded.Contains($actual)) { throw 'Missing hcsdiag guard.' }
    & ([scriptblock]::Create($decoded.Replace($actual,'& Test-HcsDiag')))
    $stub = [pscustomobject]@{}
    $stub | Add-Member ScriptMethod WaitForExit {}
    $stub
}

$global:VhdxTestMode = 'recover'
function Test-Recovery([string]$Name,[hashtable]$Values,[int]$Restarts,[int]$Starts,[int]$Elevations,[string]$ExpectedError) {
    $global:VhdxTestCase = @{ Starts=0; Restarts=0; Elevations=0; ListExit=0; HcsExit=0; RetryExit=0; FirstExit=-1
        Message='Wsl/Service/CreateInstance/CreateVm/HCS/ERROR_LOGON_TYPE_NOT_GRANTED' }
    foreach ($key in $Values.Keys) { $global:VhdxTestCase[$key] = $Values[$key] }
    $failure = $null
    try { $result = & $helper -DistributionName TestLinux } catch { $failure = $_.Exception.Message }
    if ($global:VhdxTestCase.Restarts -ne $Restarts -or $global:VhdxTestCase.Starts -ne $Starts -or $global:VhdxTestCase.Elevations -ne $Elevations -or
        ($ExpectedError -and $failure -notlike "*$ExpectedError*") -or (-not $ExpectedError -and ($failure -or $result.VmcomputeRestarted -ne [bool]$Restarts))) {
        throw "${Name}: unexpected recovery result: $failure"
    }
    "PASS: $Name"
}
Test-Recovery 'normal startup' @{FirstExit=0} 0 1 0 ''
Test-Recovery 'unrelated error' @{Message='Different error'} 0 1 0 'was not restarted'
Test-Recovery 'active WSL' @{Running='TestLinux'} 0 1 0 'Cannot confirm'
Test-Recovery 'failed WSL status' @{ListExit=1} 0 1 0 'Cannot confirm'
Test-Recovery 'failed HCS query' @{HcsExit=1} 0 1 1 'hcsdiag list failed'
Test-Recovery 'active compute system' @{Systems='active VM'} 0 1 1 'Found active compute'
Test-Recovery 'active VM worker' @{VmWorker=$true} 0 1 1 'Found active compute'
Test-Recovery 'canceled elevation' @{CancelUac=$true} 0 1 1 'UAC refusal'
Test-Recovery 'guarded restart' @{} 1 2 1 ''
Test-Recovery 'hexadecimal HCS status' @{Message='Wsl/Service/CreateInstance/CreateVm/HCS/0x80070569'} 1 2 1 ''
Test-Recovery 'failed retry does not repeat restart' @{RetryExit=1} 1 2 1 'still fails'
