#Requires -Version 7.0
[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)][ValidateNotNullOrEmpty()][string]$DistributionName
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
if (-not $IsWindows) { throw 'Run this script in PowerShell 7 on the Windows host.' }
if (-not $PSCmdlet.ShouldProcess($DistributionName, 'Start WSL and allow one guarded vmcompute restart for the known HCS logon error')) { return }

$startup = & wsl.exe -d $DistributionName -u root --exec true 2>&1 | Out-String
if ($LASTEXITCODE -eq 0) { return [pscustomobject]@{ VmcomputeRestarted = $false } }
$startup = ($startup -replace "`0", '').Trim()
if ($startup -notmatch 'Wsl/Service/CreateInstance/CreateVm/HCS/(?:0x80070569|ERROR_LOGON_TYPE_NOT_GRANTED)\b') {
    throw "WSL startup failed; vmcompute was not restarted: $startup"
}

$running = & wsl.exe --list --running --quiet 2>&1 | Out-String
if ($LASTEXITCODE -ne 0 -or ($running -replace "`0", '').Trim()) {
    throw 'Cannot confirm that all WSL distributions are stopped; vmcompute was not restarted.'
}

# Use the same elevated process for the host-wide checks and the service restart.
$worker = @'
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$hcsdiag = Join-Path ([Environment]::GetFolderPath('System')) 'hcsdiag.exe'
$systems = & $hcsdiag list 2>&1 | Out-String
if ($LASTEXITCODE -ne 0) { return 10 }
if (($systems -replace "`0", '').Trim() -or @(Get-Process -Name vmwp -ErrorAction SilentlyContinue).Count) {
    return 11
}
$service = Get-Service -Name vmcompute
if ($service.Status -ne 'Running') { return 12 }
Restart-Service -Name vmcompute -ErrorAction Stop
(Get-Service -Name vmcompute).WaitForStatus('Running', [TimeSpan]::FromSeconds(30))
return 0
'@

$principal = [Security.Principal.WindowsPrincipal]::new([Security.Principal.WindowsIdentity]::GetCurrent())
if ($principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    $exitCode = & ([scriptblock]::Create($worker))
} else {
    $command = "exit (& {`n$worker`n})"
    $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($command))
    Write-Host 'Windows administrator approval is required to check HCS and restart vmcompute.'
    $process = Start-Process -FilePath (Join-Path $PSHOME 'pwsh.exe') -Verb RunAs -WindowStyle Hidden -ArgumentList @('-NoProfile','-EncodedCommand',$encoded) -PassThru
    $process.WaitForExit()
    $exitCode = $process.ExitCode
}
if ($null -eq $exitCode) { throw 'The elevated HCS check did not report a completion status.' }
switch ($exitCode) {
    0 { break }
    10 { throw 'hcsdiag list failed.' }
    11 { throw 'Found active compute systems or VM worker processes.' }
    12 { throw 'vmcompute was not in the Running state.' }
    default { throw "The elevated HCS check did not complete ($exitCode)." }
}

Write-Host 'vmcompute restarted once. Retrying WSL startup.'
$retry = & wsl.exe -d $DistributionName -u root --exec true 2>&1 | Out-String
if ($LASTEXITCODE -ne 0) { throw "WSL startup still fails after the vmcompute restart: $(($retry -replace "`0", '').Trim())" }
[pscustomobject]@{ VmcomputeRestarted = $true }
