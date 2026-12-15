[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Disc,
    [switch]$WithSetup,
    [string]$SetupDirectory,
    [string]$ToolsDirectory,
    [ValidateRange(1,4)][int]$RenderScale = 1,
    [ValidateSet('classic','racing-triggers','wheel')][string]$ControllerLayout = 'classic',
    [ValidateSet('English','Russian')][string]$DiscLanguage = 'English'
)

$ErrorActionPreference = 'Stop'
# Fixed guest button events do not exercise host controller hardware.
$root = Split-Path -Parent $PSScriptRoot
$session = Join-Path $root ('local/qa/' + [guid]::NewGuid().ToString('N'))
$frames = @(2700,6100,10310,12700,13200,13740,14290)
$options = @{
    Disc = $Disc
    DataDirectory = $session
    Mode = 'Play'
    Headless = $true
    Direct = !$WithSetup
    TestClock = 1700000000
    FrameLimit = ($frames[-1] + 30)
    CaptureFrame = $frames
    RenderScale = $RenderScale
    ControllerLayout = $ControllerLayout
    Press = ('800:cross:12 1250:cross:12 1600:start:12 1950:cross:12 2200:start:12 2660:start:12 3120:start:12 3720:cross:12 4090:cross:12 4650:start:12 5200:start:12 5580:cross:12 6250:cross:12 6730:cross:12 7210:cross:12 7600:cross:12 8000:cross:7 8125:cross:7 8250:cross:7 8375:cross:7 8500:cross:7 8625:cross:7 8750:cross:7 8875:cross:7 9000:cross:7 9125:cross:7 9250:cross:7 9375:cross:7 9500:cross:7 10430:cross:12 10600:cross:12 10800:cross:12 11100:cross:12 11400:cross:1000 12530:cross:1200 13750:square:500' -split ' ')
}
if ($SetupDirectory) { $options.SetupDirectory = $SetupDirectory }
if ($ToolsDirectory) { $options.ToolsDirectory = $ToolsDirectory }
$options.DiscLanguage = $DiscLanguage
if ($WithSetup) {
    # Never label a live-compilation fallback as a warmed test.
    $options.WarningAction = 'Stop'
}
Write-Host "Fresh test profile: $session"
& (Join-Path $PSScriptRoot 'Run-Windows.ps1') @options
$logs = @(Get-ChildItem -LiteralPath "$session/logs" -Filter '*.stderr.log' -File)
if ($logs.Count -ne 1 -or !(Select-String -LiteralPath $logs[0].FullName -SimpleMatch "stopped after $($options.FrameLimit) frames" -Quiet)) {
    throw 'The guest did not reach the requested frame limit.'
}
$waits = @(Select-String -LiteralPath $logs[0].FullName -Pattern '\[ee-live .*game waits')
$mode = if ($WithSetup) { 'setup requested' } else { 'cold profile' }
Write-Host "Blocking EE compilations during play ($mode): $($waits.Count)"
foreach ($n in $frames) {
    $file = Join-Path "$session/frames" ('frame_{0:D5}.ppm' -f $n)
    if (!(Test-Path -LiteralPath $file -PathType Leaf) -or (Get-Item -LiteralPath $file).Length -lt 16) {
        throw "Missing or incomplete capture at frame $n"
    }
}
Write-Output "Capture complete. Review Quest, car shop, C1 Inner Loop, acceleration and braking in $session/frames."
