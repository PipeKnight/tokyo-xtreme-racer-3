[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Disc,
    [switch]$Battle,
    [switch]$WithSetup,
    [switch]$MeasurePacing,
    [switch]$RecordGameAudio,
    [ValidateSet('Auto','On','Off')][string]$VSync = 'Auto',
    [ValidatePattern('^[0-9]{3,4}x[0-9]{3,4}$')][string]$WindowSize = '1280x720',
    [switch]$VirtualWheel,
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
if ($Battle) {
    # Approach the first rival at a controlled speed and flash the lights in the tunnel.
    # This profile is new, so formatting its card cannot overwrite a player's progress.
    $options.Press = @($options.Press | Where-Object { [int]($_.Split(':')[0]) -lt 12500 }) + @(
        '12500:cross:1900', '14450:r2:48', '14515:r2:24', '14555:r2:14', '14583:r2:14', '14620:r2:14',
        '14760:cross:2400', '17195:cross:2600', '17210:right:13', '17250:left:7',
        '19955:cross:12', '20200:cross:12', '21650:start:12', '22005:up:9', '22105:cross:10',
        '22260:left:10', '22355:cross:10', '23750:up:8', '23830:up:8', '23950:cross:10',
        '24550:up:8', '24630:up:8', '24730:cross:10', '25560:cross:10', '26360:left:10', '26470:cross:12'
    )
    $frames = @(6100,10310,14490,14590,15200,15390,15395,15398,15400,15402,15405,15410,15420,15440,15460,15500,15560,15600,17170,17500,18300,20330,21950,22195,23650,24710,26280,27500,28250)
    $options.FrameLimit = 28400
    $options.CaptureFrame = $frames
}
if ($SetupDirectory) { $options.SetupDirectory = $SetupDirectory }
if ($ToolsDirectory) { $options.ToolsDirectory = $ToolsDirectory }
$options.DiscLanguage = $DiscLanguage
if ($WithSetup) {
    # Never label a live-compilation fallback as a warmed test.
    $options.WarningAction = 'Stop'
}
Write-Host "Fresh test profile: $session"
if ($RecordGameAudio -and !$MeasurePacing) { throw 'Use -RecordGameAudio with -MeasurePacing.' }
if ($MeasurePacing -and $VirtualWheel) { throw 'The virtual wheel test uses uncapped frame capture. Run pacing separately.' }
if ($MeasurePacing) {
    $options.Headless = $false
    $options.Remove('CaptureFrame')
    $options.MeasurePacing = $true
    $options.RecordGameAudio = $RecordGameAudio
    $options.WindowSize = $WindowSize
    $options.VSync = $VSync
}
if ($VirtualWheel) {
    if ($Battle) { throw 'Run the virtual wheel route separately.' }
    & (Join-Path $PSScriptRoot 'Test-VirtualWheel.ps1') -Options $options -Drive 12500 -Brake 13550 -End 14150
    return
}
& (Join-Path $PSScriptRoot 'Run-Windows.ps1') @options
$logs = @(Get-ChildItem -LiteralPath "$session/logs" -Filter '*.stderr.log' -File)
if ($logs.Count -ne 1 -or !(Select-String -LiteralPath $logs[0].FullName -SimpleMatch "stopped after $($options.FrameLimit) frames" -Quiet)) {
    throw 'The guest did not reach the requested frame limit.'
}
$waits = @(Select-String -LiteralPath $logs[0].FullName -Pattern '\[ee-live .*game waits')
$mode = if ($WithSetup) { 'setup requested' } else { 'cold profile' }
Write-Host "Blocking EE compilations during play ($mode): $($waits.Count)"
if ($MeasurePacing) {
    $timings = @((Get-ChildItem -LiteralPath "$session/logs" -Filter '*.frames.csv' -File))
    $sound = @(Select-String -LiteralPath $logs[0].FullName -Pattern '^\[audio\] the device got ')
    if ($timings.Count -ne 1 -or $timings[0].Length -lt 100 -or !$sound.Count -or
        (Select-String -LiteralPath $logs[0].FullName -Pattern 'PS2_NO_LIMIT is set|PS2_NO_LIMIT=1')) {
        throw 'Missing frame timing or audio summary, or speed limiter disabled.'
    }
    if ($RecordGameAudio) {
        $wav = @(Get-ChildItem -LiteralPath "$session/logs" -Filter '*.heard.wav' -File)
        if ($wav.Count -ne 1 -or $wav[0].Length -le 44) { throw 'Game audio was not captured.' }
        Write-Host "Local game audio: $($wav[0].FullName)"
    }
    Write-Host $sound[-1].Line
    Write-Output "Frame times: $($timings[0].FullName)"
    Write-Output 'Timing run only. Repeat without -MeasurePacing for images and save verification.'
    return
}
foreach ($n in $frames) {
    $file = Join-Path "$session/frames" ('frame_{0:D5}.ppm' -f $n)
    if (!(Test-Path -LiteralPath $file -PathType Leaf) -or (Get-Item -LiteralPath $file).Length -lt 16) {
        throw "Missing or incomplete capture at frame $n"
    }
}
if ($Battle) {
    $cards = @(Get-ChildItem -LiteralPath $session -Filter 'txr3-*.ps2' -File)
    if ($cards.Count -ne 1 -or !(Select-String -LiteralPath $logs[0].FullName -SimpleMatch 'card file written' -Quiet)) {
        throw 'No card write was recorded. Review the result and save prompts.'
    }
    $reload = [IO.Directory]::CreateDirectory((Join-Path $session 'reload')).FullName
    Copy-Item -LiteralPath $cards[0].FullName -Destination $reload
    $options.DataDirectory = $reload
    $options.Direct = $true
    $options.FrameLimit = 6200
    $options.Press = @($options.Press | Where-Object { [int]($_.Split(':')[0]) -le 4090 }) + @('5120:r2:230','5650:triangle:10','5810:r2:205')
    $options.CaptureFrame = @(2900,4050,4510,4980,5250,5450,5930)
    & (Join-Path $PSScriptRoot 'Run-Windows.ps1') @options
    $reloadLogs = @(Get-ChildItem -LiteralPath "$reload/logs" -Filter '*.stderr.log' -File)
    if ($reloadLogs.Count -ne 1 -or
        !(Select-String -LiteralPath $reloadLogs[0].FullName -SimpleMatch 'stopped after 6200 frames' -Quiet) -or
        !(Select-String -LiteralPath $reloadLogs[0].FullName -Pattern '[1-9][0-9]* page reads, 0 page writes' -Quiet)) {
        throw 'Expected a separate boot reading the copied card without overwriting it.'
    }
    $copy = Join-Path $reload $cards[0].Name
    if ((Get-FileHash -LiteralPath $cards[0].FullName).Hash -ne (Get-FileHash -LiteralPath $copy).Hash) {
        throw 'Reload changed the copied card.'
    }
    foreach ($n in $options.CaptureFrame) {
        $path = Join-Path "$reload/frames" ('frame_{0:D5}.ppm' -f $n)
        if (!(Test-Path -LiteralPath $path -PathType Leaf) -or (Get-Item -LiteralPath $path).Length -lt 16) {
            throw "Missing or incomplete reload capture at frame $n"
        }
    }
    Write-Output "Compare the battle result and day summary in $session/frames with the restored garage and battle statistics in $reload/frames."
    return
}
Write-Output "Capture complete. Review Quest, car shop, C1 Inner Loop, acceleration and braking in $session/frames."
