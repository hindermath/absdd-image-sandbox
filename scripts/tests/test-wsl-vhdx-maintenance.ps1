#Requires -Version 7.0
# Command doubles only. No live WSL, service restart, DiskPart, or elevation.
$ErrorActionPreference = 'Stop'
$maintenance = Split-Path -Parent $PSScriptRoot
$main = Join-Path $maintenance 'compress-wsl-vhdx.ps1'
$helper = Join-Path $maintenance 'start-wsl-after-compaction.ps1'

function wsl.exe {
    if ($script:VhdxTestMode -eq 'compact') {
        if ($args -notcontains 'is-active') { throw 'Unexpected direct WSL call in compaction test.' }
        $script:LASTEXITCODE = [int](-not $script:Case.ServiceActive)
        return
    }
    if ($args[0] -eq '--list') {
        $script:LASTEXITCODE = $script:VhdxTestCase.ListExit
        if ($script:VhdxTestCase.Running) { $script:VhdxTestCase.Running }
        return
    }
    if ($args -notcontains 'true') { throw 'Unexpected WSL call in recovery test.' }
    $script:VhdxTestCase.Starts++
    $script:LASTEXITCODE = if ($script:VhdxTestCase.Starts -eq 1) { $script:VhdxTestCase.FirstExit } else { $script:VhdxTestCase.RetryExit }
    if ($LASTEXITCODE) { $script:VhdxTestCase.Message }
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
    if ($Argv -contains 'systemctl' -and $Argv -contains 'start') {
        if ($Argv[-1] -ne 'docker.service') { throw 'Unexpected service start.' }
        $s.ServiceActive = $true
        $s.Events.Add('service-start')
        return
    }
    if ($Argv -contains 'cat') { return 'systemd' }
    if ($Argv -contains 'list-units') { return 'docker.service loaded active running Docker' }
    if ($Argv -contains 'df') { return "Type 1B-blocks`next4 4096" }
    if ($Argv -contains 'sha256sum') { return 'fixture checksum' }
    if ($Argv -contains 'pg_isready') { return }
    if ($Argv -contains 'ps' -and $Argv -contains 'comm=') { return }
    if ($Argv -contains 'ps') {
        if ($Argv -contains 'docker' -and -not $s.ServiceActive) { throw 'Docker service was not restored.' }
        if ($Argv -contains 'docker' -and $s.ContainerRunning) { return ('a' * 64) }
        return
    }
    if ($Argv -contains 'stop' -and $Argv -contains 'docker') { $s.ContainerRunning = $false; $s.Events.Add('container-stop'); return }
    if ($Argv -contains 'start' -and $Argv -contains 'docker') { $s.ContainerRunning = $true; $s.Events.Add('container-start'); return }
    if ($Argv -contains 'sh') { return 'no' }
    if ($Argv -contains 'test') { return }
    if ($Argv -contains '/usr/sbin/fstrim') { $s.Events.Add("trim:$($Argv[1])"); return }
    if ($Argv -contains 'sync') { return }
    if ($Argv -contains 'poweroff') { $s.ServiceActive = $false; $s.Wsl = @($s.Wsl | Where-Object { $_ -ne 'TestLinux' }); $s.Events.Add('linux-stop'); return }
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
$sim = [scriptblock]::Create(($source -replace '(?m)^if \(-not \$IsWindows\).*$', '').Replace('$PSScriptRoot', ("'" + $maintenance.Replace("'","''") + "'")))
$script:VhdxTestMode = 'compact'
function Test-Compaction([string]$Name, [hashtable]$Options, [string[]]$ExpectedEvents, [string]$ExpectedError, [string]$ExtraDistro, [switch]$Locked) {
    $wsl = @('TestLinux','podman-machine-default')
    if ($ExtraDistro) { $wsl += $ExtraDistro }
    $script:Case = @{ Wsl=$wsl; Events=[Collections.Generic.List[string]]::new(); ContainerRunning=$true; ServiceActive=$true; Locked=$Locked }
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
Test-Compaction 'single distro restores a service disabled at boot' @{AcknowledgeNoBackup=$true} ($single + @('compact:1','service-start','container-start')) '' 'OtherLinux'
Test-Compaction 'locked VHDX restores without diskpart' @{AcknowledgeNoBackup=$true} ($single + @('service-start','container-start')) 'Simulated VHDX lock' '' -Locked
Test-Compaction 'two disks and graceful return' @{AllWslShutdown=$true; IncludePodmanVhdx=$true; AcknowledgeNoBackup=$true} @('container-stop','trim:TestLinux','trim:podman-machine-default','podman-stop','linux-stop','shutdown','compact:2','service-start','container-start','podman-start') '' ''

function Test-HcsDiag {
    $script:LASTEXITCODE = $script:VhdxTestCase.HcsExit
    if ($script:VhdxTestCase.Systems) { $script:VhdxTestCase.Systems }
}
function Invoke-TestGetProcess {
    [CmdletBinding()]param([string]$Name)
    if ($Name -ne 'vmwp') { throw 'Unexpected process check.' }
    if ($script:VhdxTestCase.VmWorker) { [pscustomobject]@{Id=5678} }
}
function Invoke-TestGetService {
    param([string]$Name)
    if ($Name -ne 'vmcompute') { throw 'Unexpected service check.' }
    $service = [pscustomobject]@{Status='Running'}
    $service | Add-Member ScriptMethod WaitForStatus { param($State,$Timeout) }
    $service
}
function Invoke-TestRestartService {
    [CmdletBinding()]param([string]$Name)
    if ($Name -ne 'vmcompute') { throw 'Unexpected service restart.' }
    $script:VhdxTestCase.Restarts++
}
function Invoke-TestStartProcess {
    param([string]$FilePath,[string]$Verb,[string]$WindowStyle,[string[]]$ArgumentList,[switch]$PassThru)
    $script:VhdxTestCase.Elevations++
    if ($Verb -ne 'RunAs' -or $WindowStyle -ne 'Hidden' -or -not $PassThru) { throw 'Unexpected elevated invocation.' }
    if ($script:VhdxTestMode -ne 'recover' -or $script:VhdxTestCase.CancelUac) { throw 'Simulated UAC refusal.' }
    $decoded = [Text.Encoding]::Unicode.GetString([Convert]::FromBase64String($ArgumentList[-1]))
    if (-not $decoded.Contains('& $hcsdiag list')) { throw 'Missing hcsdiag guard.' }
    $decoded = $decoded.Replace('exit (& {', '& {').TrimEnd().TrimEnd(')')
    $decoded = $decoded.Replace('& $hcsdiag list', '& Test-HcsDiag')
    foreach ($command in @('Get-Process','Get-Service','Restart-Service')) {
        $decoded = $decoded.Replace($command, ('Invoke-Test' + $command.Replace('-', '')))
    }
    $stub = [pscustomobject]@{ ExitCode = & ([scriptblock]::Create($decoded)) }
    $stub | Add-Member ScriptMethod WaitForExit {}
    $stub
}

$helperSource = Get-Content -LiteralPath $helper -Raw
$helperSource = $helperSource -replace '(?m)^if \(-not \$IsWindows\).*$', ''
$helperSource = $helperSource.Replace('$principal = [Security.Principal.WindowsPrincipal]::new([Security.Principal.WindowsIdentity]::GetCurrent())', '')
$helperSource = $helperSource.Replace('$principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)', '$false')
$helperSource = $helperSource.Replace('Start-Process -FilePath', 'Invoke-TestStartProcess -FilePath')
$recovery = [scriptblock]::Create($helperSource)

$script:VhdxTestMode = 'recover'
function Test-Recovery([string]$Name,[hashtable]$Values,[int]$Restarts,[int]$Starts,[int]$Elevations,[string]$ExpectedError) {
    $script:VhdxTestCase = @{ Starts=0; Restarts=0; Elevations=0; ListExit=0; HcsExit=0; RetryExit=0; FirstExit=-1
        Message='Wsl/Service/CreateInstance/CreateVm/HCS/ERROR_LOGON_TYPE_NOT_GRANTED' }
    foreach ($key in $Values.Keys) { $script:VhdxTestCase[$key] = $Values[$key] }
    $failure = $null
    try { $result = & $recovery -DistributionName TestLinux } catch { $failure = $_.Exception.Message }
    if ($script:VhdxTestCase.Restarts -ne $Restarts -or $script:VhdxTestCase.Starts -ne $Starts -or $script:VhdxTestCase.Elevations -ne $Elevations -or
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

# Execute the actual compaction coordinator and worker. Replace only the OS
# boundaries for elevation, protected-directory creation, and DiskPart.
foreach ($node in $ast.FindAll({param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst]},$false)) {
    if ($node.Name -in @('Invoke-Compaction', 'Invoke-CompactionWorker')) {
        $definition = $node.Extent.Text.Replace('Start-Process -FilePath', 'Invoke-TestCompactionProcess -FilePath')
        . ([scriptblock]::Create($definition))
    }
}
function Test-CompactionAdministrator { return $false }
function New-DiskPartDirectory {
    $script:Worker.Directory = [IO.Directory]::CreateTempSubdirectory('wsl-compaction-test-').FullName
    $script:Worker.Directory
}
function Invoke-DiskPartScript([string]$Path) {
    $script:Worker.Calls++
    $commands = [IO.File]::ReadAllLines($Path)
    $expected = @(foreach ($disk in $script:Worker.Paths) { "select vdisk file=`"$disk`""; 'compact vdisk' }) + @('exit')
    if (($commands -join '|') -cne ($expected -join '|')) { throw 'Unexpected DiskPart command script.' }
    $script:Worker.DiskPartExit
}
function Invoke-TestCompactionProcess([string]$FilePath,[string]$Verb,[string]$WindowStyle,[string[]]$ArgumentList,[switch]$PassThru) {
    if ($Verb -ne 'RunAs' -or $WindowStyle -ne 'Hidden' -or -not $PassThru) { throw 'Unexpected compaction launch.' }
    if ($script:Worker.Cancel) { throw 'Simulated UAC refusal.' }
    $decoded = [Text.Encoding]::Unicode.GetString([Convert]::FromBase64String($ArgumentList[-1]))
    $decoded = $decoded.Replace('exit (Invoke-CompactionWorker $paths)', 'Invoke-CompactionWorker $paths')
    $exitCode = switch ($script:Worker.Status) {
        'missing' { $null }
        'invalid' { 99 }
        default { & ([scriptblock]::Create($decoded)) }
    }
    $stub = [pscustomobject]@{ ExitCode = $exitCode }
    $stub | Add-Member ScriptMethod WaitForExit {}
    $stub
}
function Test-Worker([string]$Name,[string[]]$Paths,[int]$Calls,[string]$ExpectedError,[hashtable]$Options=@{}) {
    $script:Worker = @{ Paths=$Paths; Calls=0; DiskPartExit=0; Status=''; Cancel=$false; Directory=$null }
    foreach ($key in $Options.Keys) { $script:Worker[$key] = $Options[$key] }
    $failure = $null
    try { Invoke-Compaction $Paths } catch { $failure = $_.Exception.Message }
    if (($ExpectedError -and $failure -notlike "*$ExpectedError*") -or (-not $ExpectedError -and $failure) -or
        $script:Worker.Calls -ne $Calls -or ($script:Worker.Directory -and (Test-Path -LiteralPath $script:Worker.Directory))) {
        throw "${Name}: unexpected elevated result: $failure"
    }
    "PASS: $Name"
}
$fixtures = [IO.Directory]::CreateTempSubdirectory('wsl-compaction-disks-').FullName
try {
    $disk1, $disk2 = @('first disk.vhdx', "second's disk.vhdx" | ForEach-Object { Join-Path $fixtures $_ })
    foreach ($disk in @($disk1,$disk2)) { [IO.File]::WriteAllText($disk, 'fixture') }
    Test-Worker 'elevated single disk' @($disk1) 1 ''
    Test-Worker 'elevated two disks' @($disk1,$disk2) 1 ''
    $lock = [IO.File]::Open($disk2, 'Open', 'ReadWrite', 'None')
    try { Test-Worker 'elevated lock recheck' @($disk1,$disk2) 0 'recheck could not open' }
    finally { $lock.Dispose() }
    Test-Worker 'compaction UAC cancellation' @($disk1) 0 'UAC refusal' @{Cancel=$true}
    Test-Worker 'DiskPart nonzero may mean partial compaction' @($disk1,$disk2) 1 'may already have been compacted' @{DiskPartExit=1}
    Test-Worker 'missing worker status' @($disk1) 0 'did not report a completion status' @{Status='missing'}
    Test-Worker 'invalid worker status' @($disk1) 0 'no recognized completion status' @{Status='invalid'}
} finally { [IO.Directory]::Delete($fixtures, $true) }
