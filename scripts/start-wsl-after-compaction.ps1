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
param([string]$ResultPath)
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$result = [ordered]@{ Restarted = $false; Error = $null }
try {
    $systems = & "$env:SystemRoot\System32\hcsdiag.exe" list 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) { throw 'hcsdiag list failed.' }
    if (($systems -replace "`0", '').Trim() -or @(Get-Process -Name vmwp -ErrorAction SilentlyContinue).Count) {
        throw 'Found active compute systems or VM worker processes.'
    }
    $service = Get-Service -Name vmcompute
    if ($service.Status -ne 'Running') { throw 'vmcompute was not in the Running state.' }
    Restart-Service -Name vmcompute -ErrorAction Stop
    $result.Restarted = $true
    (Get-Service -Name vmcompute).WaitForStatus('Running', [TimeSpan]::FromSeconds(30))
} catch {
    $result.Error = $_.Exception.Message
}
[IO.File]::WriteAllText($ResultPath, ($result | ConvertTo-Json -Compress))
'@

$resultPath = Join-Path $env:TEMP ([guid]::NewGuid().ToString() + '.vmcompute.json')
try {
    $principal = [Security.Principal.WindowsPrincipal]::new([Security.Principal.WindowsIdentity]::GetCurrent())
    if ($principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        & ([scriptblock]::Create($worker)) $resultPath
    } else {
        $command = "& {`n$worker`n} '" + $resultPath.Replace("'", "''") + "'"
        $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($command))
        Write-Host 'Windows administrator approval is required to check HCS and restart vmcompute.'
        $process = Start-Process -FilePath (Join-Path $PSHOME 'pwsh.exe') -Verb RunAs -WindowStyle Hidden -ArgumentList @('-NoProfile','-EncodedCommand',$encoded) -PassThru
        $process.WaitForExit()
    }
    if (-not (Test-Path -LiteralPath $resultPath -PathType Leaf)) { throw 'The elevated HCS check did not return a result.' }
    $result = Get-Content -LiteralPath $resultPath -Raw | ConvertFrom-Json
    if ($result.Error -or -not $result.Restarted) { throw "vmcompute recovery did not complete: $($result.Error)" }
} finally {
    if (Test-Path -LiteralPath $resultPath) { Remove-Item -LiteralPath $resultPath -ErrorAction SilentlyContinue }
}

Write-Host 'vmcompute restarted once. Retrying WSL startup.'
$retry = & wsl.exe -d $DistributionName -u root --exec true 2>&1 | Out-String
if ($LASTEXITCODE -ne 0) { throw "WSL startup still fails after the vmcompute restart: $(($retry -replace "`0", '').Trim())" }
[pscustomobject]@{ VmcomputeRestarted = $true }
