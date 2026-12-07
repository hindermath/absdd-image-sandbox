#Requires -Version 7.0
<#
.SYNOPSIS
Compacts registered WSL 2 virtual disks from the Windows host.
.DESCRIPTION
This maintenance operation needs downtime and does not create backups. See
docs/wsl-vhdx-wartung.md before running it without -WhatIf.
#>
[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)][ValidateNotNullOrEmpty()][string]$DistributionName,
    [ValidateNotNullOrEmpty()][string]$PodmanMachineName = 'podman-machine-default',
    [switch]$IncludePodmanVhdx,
    [switch]$AllWslShutdown,
    [switch]$RecoverVmcompute,
    [switch]$AcknowledgeNoBackup
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false

function Invoke-Checked([string]$File, [string[]]$Argv) {
    $output = & $File @Argv
    if ($LASTEXITCODE -ne 0) { throw "Command failed ($LASTEXITCODE): $File $($Argv -join ' ')" }
    (($output -join "`n") -replace "`0", '').Trim()
}

function Invoke-Linux([string]$Name, [string[]]$Argv) {
    Invoke-Checked wsl.exe (@('-d',$Name,'-u','root','--exec') + $Argv)
}

function Get-RunningDistributions {
    (Invoke-Checked wsl.exe @('--list','--running','--quiet')) -split '\r?\n' |
        ForEach-Object { $_.Trim() } | Where-Object { $_ }
}

function Get-VhdxTarget([string]$Name) {
    $entries = @(Get-ChildItem 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Lxss' |
        ForEach-Object { Get-ItemProperty $_.PSPath } | Where-Object DistributionName -CEQ $Name)
    if ($entries.Count -ne 1 -or $entries[0].Version -ne 2) { throw "Expected one registered WSL 2 distribution: $Name" }
    $entry = $entries[0]
    if ($entry.VhdFileName -and $entry.VhdFileName -cne 'ext4.vhdx') { throw "Nonstandard WSL disk name: $Name" }
    $disk = Get-Item -LiteralPath (Join-Path $entry.BasePath 'ext4.vhdx')
    $unsupported = [IO.FileAttributes]'SparseFile,Compressed,Encrypted,ReparsePoint'
    if ($disk.PSIsContainer -or $disk.FullName -notmatch '^[A-Za-z]:\\' -or $disk.FullName -match '["\r\n]' -or ($disk.Attributes -band $unsupported)) {
        throw "Unsupported WSL VHDX file: $Name"
    }
    [pscustomobject]@{ Name=$Name; Path=$disk.FullName; BeforeBytes=$disk.Length; AfterBytes=$null; Capacity=$null; Hashes=$null }
}

function Assert-ShutdownScope([string[]]$Allowed) {
    $unknown = @(Get-RunningDistributions | Where-Object { $_ -cnotin $Allowed })
    if ($unknown.Count) { throw "Other WSL distributions are active: $($unknown -join ', '). No global shutdown performed." }
}

function Wait-ForGracefulShutdown([string[]]$Allowed) {
    $deadline = (Get-Date).AddSeconds(90)
    do {
        $running = @(Get-RunningDistributions)
        if (-not $running.Count) { return }
        if (@($running | Where-Object { $_ -cnotin $Allowed }).Count) {
            throw 'Another WSL distribution started during maintenance. No global shutdown performed.'
        }
        Start-Sleep -Seconds 2
    } until ((Get-Date) -ge $deadline)
    throw 'The selected distributions did not stop gracefully. No global shutdown performed.'
}

function Get-RunningContainers($Engine) {
    $ids = @(Invoke-Checked $Engine.Exe ($Engine.Prefix + @('ps','--no-trunc','--format','{{.ID}}')) |
        ForEach-Object { $_ -split '\r?\n' } | Where-Object { $_ })
    if (@($ids | Where-Object { $_ -cnotmatch '^[a-f0-9]{64}$' }).Count) { throw "Unexpected container inventory: $($Engine.Name)" }
    $ids
}

function New-Engine([string]$Name, [string]$Exe, [string[]]$Prefix) {
    $engine = [pscustomobject]@{ Name=$Name; Exe=$Exe; Prefix=$Prefix; Running=@() }
    $engine.Running = @(Get-RunningContainers $engine)
    $engine
}

function Restore-Containers($Engine) {
    if (-not $Engine.Running.Count) { return }
    $running = @(Get-RunningContainers $Engine)
    foreach ($id in $Engine.Running) {
        if ($id -cnotin $running) { Invoke-Checked $Engine.Exe ($Engine.Prefix + @('start',$id)) | Out-Null }
    }
    $running = @(Get-RunningContainers $Engine)
    if (@($Engine.Running | Where-Object { $_ -cnotin $running }).Count) { throw "Not all previously running containers restarted: $($Engine.Name)" }
}

function Get-RootCapacity([string]$Name) {
    $line = ((Invoke-Linux $Name @('df','-B1','--output=fstype,size','/')) -split '\r?\n')[-1].Trim()
    if ($line -notmatch '^ext4\s+([0-9]+)$') { throw "Expected an ext4 root filesystem: $Name" }
    [long]$Matches[1]
}

function Wait-Offline([object[]]$Targets) {
    $deadline = (Get-Date).AddSeconds(180)
    do {
        $running = @(Get-RunningDistributions)
        if (-not @($Targets | Where-Object { $_.Name -cin $running }).Count) {
            try {
                foreach ($target in $Targets) {
                    $handle = [IO.File]::Open($target.Path, 'Open', 'ReadWrite', 'None')
                    $handle.Dispose()
                }
                return
            } catch [IO.IOException] { }
              catch [UnauthorizedAccessException] { }
        }
        Start-Sleep -Seconds 2
    } until ((Get-Date) -ge $deadline)
    throw 'A selected distribution or VHDX is still active or locked. No DiskPart action performed.'
}

function Invoke-Compaction([string[]]$Paths) {
    # Keep the WSL inventory in the caller's account; elevate only the DiskPart worker.
    $worker = @'
param([string]$ResultPath, [string]$PathJson)
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$result = [ordered]@{ Completed = 0; Error = $null }
try {
    $paths = @($PathJson | ConvertFrom-Json)
    foreach ($path in $paths) {
        $handle = [IO.File]::Open($path, 'Open', 'ReadWrite', 'None')
        $handle.Dispose()
    }
    $commands = "$ResultPath.diskpart.txt"
    try {
        $operations = @(foreach ($path in $paths) { "select vdisk file=`"$path`""; 'compact vdisk' }) + @('exit')
        [IO.File]::WriteAllLines($commands, $operations, [Text.UTF8Encoding]::new($false))
        $output = & "$env:SystemRoot\System32\diskpart.exe" /s $commands 2>&1 | Out-String
        if ($LASTEXITCODE -ne 0) { throw "DiskPart failed ($LASTEXITCODE); some disks may already have been compacted: $output" }
        $result.Completed = $paths.Count
    } finally {
        if (Test-Path -LiteralPath $commands) { Remove-Item -LiteralPath $commands -ErrorAction SilentlyContinue }
    }
} catch { $result.Error = $_.Exception.Message }
[IO.File]::WriteAllText($ResultPath, ($result | ConvertTo-Json -Compress))
'@
    $pathJson = ConvertTo-Json -InputObject $Paths -Compress
    $resultPath = Join-Path $env:TEMP ([guid]::NewGuid().ToString() + '.wsl-compact.json')
    try {
        $principal = [Security.Principal.WindowsPrincipal]::new([Security.Principal.WindowsIdentity]::GetCurrent())
        if ($principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
            & ([scriptblock]::Create($worker)) $resultPath $pathJson
        } else {
            $command = "& {`n$worker`n} '" + $resultPath.Replace("'", "''") + "' '" + $pathJson.Replace("'", "''") + "'"
            $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($command))
            Write-Host 'Windows administrator approval is required for DiskPart.'
            $process = Start-Process -FilePath (Join-Path $PSHOME 'pwsh.exe') -Verb RunAs -WindowStyle Hidden -ArgumentList @('-NoProfile','-EncodedCommand',$encoded) -PassThru
            $process.WaitForExit()
        }
        if (-not (Test-Path -LiteralPath $resultPath -PathType Leaf)) { throw 'The elevated DiskPart worker did not return a result.' }
        $result = Get-Content -LiteralPath $resultPath -Raw | ConvertFrom-Json
        if ($result.Error -or $result.Completed -ne $Paths.Count) {
            throw "DiskPart completed $($result.Completed) of $($Paths.Count) disks: $($result.Error)"
        }
    } finally {
        if (Test-Path -LiteralPath $resultPath) { Remove-Item -LiteralPath $resultPath -ErrorAction SilentlyContinue }
    }
}

function Assert-FilesystemUnchanged($Target) {
    if ((Get-RootCapacity $Target.Name) -ne $Target.Capacity -or
        (Invoke-Linux $Target.Name @('sha256sum','/etc/os-release','/etc/fstab')) -cne $Target.Hashes) {
        throw "Filesystem capacity or reference hashes changed: $($Target.Name)"
    }
}

if (-not $IsWindows) { throw 'Run this script in PowerShell 7 on the Windows host.' }
if (($IncludePodmanVhdx -or $RecoverVmcompute) -and -not $AllWslShutdown) {
    throw '-IncludePodmanVhdx and -RecoverVmcompute require -AllWslShutdown.'
}
if ($DistributionName -ceq $PodmanMachineName) { throw 'Select the Linux distribution separately from the Podman machine.' }
$recoveryScript = Join-Path $PSScriptRoot 'start-wsl-after-compaction.ps1'
if ($RecoverVmcompute -and -not (Test-Path -LiteralPath $recoveryScript -PathType Leaf)) { throw 'Missing start-wsl-after-compaction.ps1 next to this script.' }
Get-Command wsl.exe,diskpart.exe | Out-Null
$targets = @(Get-VhdxTarget $DistributionName)
if ($IncludePodmanVhdx) {
    $targets += Get-VhdxTarget $PodmanMachineName
    if ($targets[0].Path -eq $targets[1].Path) { throw 'The selected distributions share a VHDX path.' }
}
$scope = if ($AllWslShutdown) { 'full WSL shutdown' } else { "stop $DistributionName only" }
if ($WhatIfPreference) {
    $null = $PSCmdlet.ShouldProcess(($targets.Path -join ', '), "Trim and compact; $scope; no backup created")
    return
}
if (-not $AcknowledgeNoBackup) { throw 'Create a backup separately or accept the risk with -AcknowledgeNoBackup. Use -WhatIf for a preview.' }
if (-not $PSCmdlet.ShouldProcess(($targets.Path -join ', '), "Trim and compact; $scope; no backup created")) { return }

$allowed = @($DistributionName,$PodmanMachineName)
$runningBefore = @(Get-RunningDistributions)
if ($DistributionName -cnotin $runningBefore -or ($IncludePodmanVhdx -and $PodmanMachineName -cnotin $runningBefore)) {
    throw 'Start the selected distributions before maintenance, or use -WhatIf.'
}
if ($AllWslShutdown) { Assert-ShutdownScope $allowed }
$stopPodman = $AllWslShutdown -and $PodmanMachineName -cin $runningBefore
$podmanEngines = @()
if ($stopPodman) {
    $machines = @(Invoke-Checked podman.exe @('machine','list','--format','json') | ConvertFrom-Json |
        Where-Object Name -CEQ $PodmanMachineName)
    if ($machines.Count -ne 1 -or $machines[0].VMType -ne 'wsl' -or -not $machines[0].Running) {
        throw 'Expected an active Podman machine with the WSL provider.'
    }
    $connections = @(Invoke-Checked podman.exe @('system','connection','list','--format','json') | ConvertFrom-Json |
        Where-Object { $_.IsMachine -and $_.Name -cin @($PodmanMachineName,"$PodmanMachineName-root") })
    if (-not $connections.Count) { throw 'No verified Podman machine connection found.' }
    $podmanEngines = @(foreach ($connection in $connections) {
        New-Engine $connection.Name podman.exe @('--connection',$connection.Name)
    })
}

if ((Invoke-Linux $DistributionName @('cat','/proc/1/comm')) -cne 'systemd') { throw 'The Linux target must use systemd.' }
$services = @((Invoke-Linux $DistributionName @('systemctl','list-units','--plain','--type=service','--state=running','--no-legend','--no-pager')) -split '\r?\n' |
    ForEach-Object { ($_.Trim() -split '\s+')[0] } | Where-Object { $_ -match '^(docker|containerd|postgresql(?:@[^ ]+)?)[.]service$' })
$rootPrefix = @('-d',$DistributionName,'-u','root','--exec')
$userPrefix = @('-d',$DistributionName,'--exec')
$linuxEngines = @(if ('docker.service' -in $services) {
    New-Engine Docker wsl.exe ($rootPrefix + @('docker','--host','unix:///var/run/docker.sock'))
})
foreach ($prefix in @($rootPrefix,$userPrefix)) {
    $hasPodman = Invoke-Checked wsl.exe ($prefix + @('sh','-c','if command -v podman >/dev/null; then echo yes; else echo no; fi'))
    if ($hasPodman -ceq 'yes') { $linuxEngines += New-Engine 'Linux Podman' wsl.exe ($prefix + @('podman','--remote=false')) }
    elseif ($hasPodman -cne 'no') { throw 'Could not check the local Linux Podman executable.' }
}

foreach ($name in @($targets.Name) + @(if ($stopPodman -and -not $IncludePodmanVhdx) { $PodmanMachineName })) {
    $busy = @( (Invoke-Linux $name @('ps','-eo','comm=')) -split '\r?\n' |
        ForEach-Object { $_.Trim() } | Where-Object { $_ -in @('apt','apt-get','dpkg','dnf','rpm','rpm-ostree','buildah','buildkitd') })
    if ($busy.Count) { throw "Package management or build processes are active in $name." }
}
foreach ($target in $targets) {
    Invoke-Linux $target.Name @('test','-x','/usr/sbin/fstrim') | Out-Null
    $target.Capacity = Get-RootCapacity $target.Name
    $target.Hashes = Invoke-Linux $target.Name @('sha256sum','/etc/os-release','/etc/fstab')
}

$compacted = $false
$vmcomputeRestarted = $false
$podmanStopAttempted = $false
$failure = $null
$recoveryErrors = [Collections.Generic.List[string]]::new()
try {
    foreach ($engine in ($linuxEngines + $podmanEngines)) {
        # A previous engine view can overlap this one when the distro's default user is root.
        foreach ($id in @(Get-RunningContainers $engine)) {
            if ($id -cnotin $engine.Running) { throw "A new container started during maintenance: $($engine.Name)" }
            Invoke-Checked $engine.Exe ($engine.Prefix + @('stop','--time','30',$id)) | Out-Null
        }
    }
    foreach ($target in $targets) {
        Write-Host (Invoke-Linux $target.Name @('/usr/sbin/fstrim','-v','/'))
        Invoke-Linux $target.Name @('sync') | Out-Null
    }
    if ($AllWslShutdown) { Assert-ShutdownScope $allowed }
    if ($stopPodman) {
        $podmanStopAttempted = $true
        Invoke-Checked podman.exe @('machine','stop',$PodmanMachineName) | Out-Host
    }
    Invoke-Linux $DistributionName @('systemctl','poweroff') | Out-Null
    if ($AllWslShutdown) {
        # Global shutdown must not interrupt another distribution, even one started mid-run.
        Wait-ForGracefulShutdown $allowed
        Assert-ShutdownScope @()
        Invoke-Checked wsl.exe @('--shutdown') | Out-Null
    }
    Wait-Offline $targets
    Invoke-Compaction $targets.Path
    foreach ($target in $targets) { $target.AfterBytes = (Get-Item -LiteralPath $target.Path).Length }
    $compacted = $true
} catch {
    $failure = $_
} finally {
    try {
        if ($compacted -and $RecoverVmcompute) {
            $vmcomputeRestarted = (& $recoveryScript -DistributionName $DistributionName -Confirm:$false).VmcomputeRestarted
        } else { Invoke-Linux $DistributionName @('true') | Out-Null }
        $deadline = (Get-Date).AddSeconds(90)
        do {
            $pending = @(foreach ($service in $services) {
                & wsl.exe @rootPrefix systemctl is-active --quiet $service
                if ($LASTEXITCODE -ne 0) { $service }
            })
            if ($pending.Count) { Start-Sleep -Seconds 2 }
        } until (-not $pending.Count -or (Get-Date) -ge $deadline)
        if ($pending.Count) { throw "Services still inactive: $($pending -join ', ')" }
        foreach ($engine in $linuxEngines) { Restore-Containers $engine }
        if ($services -match '^postgresql') { Invoke-Linux $DistributionName @('pg_isready') | Out-Host }
        if ($compacted) { Assert-FilesystemUnchanged $targets[0] }
    } catch { $recoveryErrors.Add("Linux recovery: $($_.Exception.Message)") }
    try {
        if ($podmanStopAttempted -and $PodmanMachineName -cnotin @(Get-RunningDistributions)) {
            Invoke-Checked podman.exe @('machine','start',$PodmanMachineName) | Out-Host
        }
        foreach ($engine in $podmanEngines) { Restore-Containers $engine }
        if ($compacted -and $IncludePodmanVhdx) { Assert-FilesystemUnchanged $targets[1] }
    } catch { $recoveryErrors.Add("Podman recovery: $($_.Exception.Message)") }
}

if ($compacted) {
    foreach ($target in $targets) {
        [pscustomobject]@{ Distribution=$target.Name; BeforeBytes=$target.BeforeBytes; AfterBytes=$target.AfterBytes
            SavedBytes=$target.BeforeBytes-$target.AfterBytes; VmcomputeRestarted=$vmcomputeRestarted; RecoveryVerified=($recoveryErrors.Count -eq 0) }
    }
}
foreach ($message in $recoveryErrors) { Write-Warning $message }
if ($failure) { throw $failure }
if ($recoveryErrors.Count) { throw 'Compaction completed, but recovery verification did not. Do not repeat compaction to recover services.' }
