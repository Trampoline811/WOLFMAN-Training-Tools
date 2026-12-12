param([string]$GameDir = '')
# WOLFMAN Training Tools V1.0.1 Official Release - installer. Offline Training Mode only.
# Copies the mod (and UE4SS 3.0.1 if needed) into the game's Binaries\Win64 folder.
# Everything it replaces is first backed up to Win64\WOLFMAN_Backups\<date>; Uninstall-WOLFMAN.ps1 restores it.
. (Join-Path $PSScriptRoot 'WolfmanCommon.ps1')
$pkg = Split-Path $PSScriptRoot
$src = Join-Path $pkg 'game'
function Stop-Install([string]$msg) { Write-Host "`n$msg" -ForegroundColor Red; Write-Host 'Nothing was changed.' -ForegroundColor Red; exit 1 }
Write-Host "WOLFMAN Training Tools V$WolfmanVersion - installer" -ForegroundColor Cyan

# ---- 1. package integrity ----
$sums = Join-Path $pkg 'SHA256SUMS.txt'
if (!(Test-Path -LiteralPath $sums)) { Stop-Install 'SHA256SUMS.txt is missing: extract the whole ZIP again.' }
$bad = @(Read-Manifest $sums | Where-Object { (Get-Sha256 (Join-Path $pkg $_.Rel)) -ne $_.Hash } | ForEach-Object { $_.Rel })
if ($bad) { Stop-Install ("Package files damaged or missing: " + ($bad -join ', ') + "`nDownload and extract the ZIP again.") }
Write-Host 'Package integrity verified (SHA-256).' -ForegroundColor Green

# ---- 2. game folder, game closed, game version, runtime ----
$game = Find-KofGameDir $GameDir
if (!$game) {
    Write-Host 'KOF XV was not found automatically.'
    $typed = Read-Host 'Paste the game folder (THE KING OF FIGHTERS XV) or ...\KOFXV\Binaries\Win64'
    $game = Find-KofGameDir $typed.Trim('"', ' ')
    if (!$game) { Stop-Install "KOFXV-Win64-Shipping.exe was not found there." }
}
Write-Host "Game folder: $game"
if (Test-KofRunning) { Stop-Install 'Close THE KING OF FIGHTERS XV first.' }
if ((Get-PeTimestamp (Join-Path $game $KofExe)) -ne $KofPeTimestamp) {
    Write-Host 'WARNING: this game build is not v2.52 (Steam), the version WOLFMAN V1.0.1 Official Release was made for.' -ForegroundColor Yellow
    Write-Host 'Some tools may not work; Save State disables itself on an unknown build.' -ForegroundColor Yellow
    Stop-Install 'This release requires the verified KOF XV v2.52 Steam build.'
}
$missing = Test-VcRuntime
if ($missing) {
    Write-Host ("Microsoft Visual C++ 2015-2022 x64 runtime missing: " + ($missing -join ', ')) -ForegroundColor Yellow
    Write-Host 'Install it from Microsoft: https://aka.ms/vs/17/release/vc_redist.x64.exe  then run this installer again.' -ForegroundColor Yellow
    Stop-Install 'Required runtime missing.'
}

# ---- 3. UE4SS decision ----
$ourUE = Get-Sha256 (Join-Path $src 'UE4SS.dll')
$theirUE = Get-Sha256 (Join-Path $game 'UE4SS.dll')
$installUE4SS = $true
if ($theirUE -and $theirUE -eq $ourUE -and (Get-Sha256 (Join-Path $game 'dwmapi.dll')) -eq (Get-Sha256 (Join-Path $src 'dwmapi.dll'))) {
    $installUE4SS = $false
    Write-Host 'UE4SS 3.0.1 already installed: kept as is (your UE4SS settings are not changed).' -ForegroundColor Green
} elseif ($theirUE) {
    Write-Host 'A different UE4SS version is installed. WOLFMAN V1.0.1 Official Release requires UE4SS 3.0.1.' -ForegroundColor Yellow
    Write-Host 'The current UE4SS files will be backed up and restored by the uninstaller.' -ForegroundColor Yellow
    if (!(Confirm-Choice 'Replace it with UE4SS 3.0.1?')) { Stop-Install 'Installation cancelled.' }
} elseif (Test-Path -LiteralPath (Join-Path $game 'dwmapi.dll')) {
    Write-Host 'WARNING: a dwmapi.dll that is not UE4SS exists (another mod loader?). It will be backed up and replaced.' -ForegroundColor Yellow
    if (!(Confirm-Choice 'Continue?')) { Stop-Install 'Installation cancelled.' }
}

# ---- 4. backup of everything that will be replaced ----
$stamp = Get-Date -Format yyyyMMdd_HHmmss
$bk = Join-Path $game "WOLFMAN_Backups\$stamp"
New-Item -ItemType Directory -Path $bk -Force | Out-Null
# A previous WOLFMAN install record is carried forward, so the uninstaller always knows the state before the FIRST install.
$prevFile = Join-Path $game 'Mods\WOLFMANTrainingTools\Data\WOLFMAN_INSTALL.json'
$prev = $null
if (Test-Path -LiteralPath $prevFile) { try { $prev = Get-Content -LiteralPath $prevFile -Raw | ConvertFrom-Json } catch { $prev = $null } }
$record = [ordered]@{ version = $WolfmanVersion; installed = (Get-Date -Format s); game = $game; backup = $bk
    ue4ssInstalledByWolfman = $installUE4SS; ue4ssOriginalBackup = $null; ue4ssReplaced = @(); modsTxtCreated = $false; files = @() }
if ($prev -and $prev.ue4ssInstalledByWolfman) {
    $record.ue4ssInstalledByWolfman = $true; $record.ue4ssOriginalBackup = $prev.ue4ssOriginalBackup; $record.ue4ssReplaced = @($prev.ue4ssReplaced)
}
if ($prev -and $prev.modsTxtCreated) { $record.modsTxtCreated = $true }
if ($installUE4SS -and !($prev -and $prev.ue4ssInstalledByWolfman)) {
    $record.ue4ssOriginalBackup = $bk
    foreach ($f in $UE4SSFiles) {
        $t = Join-Path $game $f
        if (Test-Path -LiteralPath $t) { Copy-Item -LiteralPath $t -Destination (Join-Path $bk $f); $record.ue4ssReplaced += $f }
    }
} elseif ($installUE4SS) {
    foreach ($f in $UE4SSFiles) { $t = Join-Path $game $f; if (Test-Path -LiteralPath $t) { Copy-Item -LiteralPath $t -Destination (Join-Path $bk $f) } }
}
foreach ($m in $ModFolders) {
    $t = Join-Path $game "Mods\$m"
    if (Test-Path -LiteralPath $t) {
        New-Item -ItemType Directory -Path (Join-Path $bk 'Mods') -Force | Out-Null
        Copy-Item -LiteralPath $t -Destination (Join-Path $bk "Mods\$m") -Recurse      # includes your Data folder
    }
}
Write-Host "Backup: $bk" -ForegroundColor Green

# ---- 5. copy files (your Data folder: settings, personal setups and reports, is kept) ----
try {
    $list = New-Object System.Collections.Generic.List[string]
    foreach ($m in $ModFolders) { Get-ChildItem -LiteralPath (Join-Path $src "Mods\$m") -Recurse -File | ForEach-Object { $list.Add($_.FullName.Substring($src.Length + 1)) } }
    if ($installUE4SS) { foreach ($f in $UE4SSFiles) { $list.Add($f) } }
    foreach ($rel in $list) {
        $to = Join-Path $game $rel
        New-Item -ItemType Directory -Path (Split-Path $to) -Force | Out-Null
        Copy-Item -LiteralPath (Join-Path $src $rel) -Destination $to -Force
        if ((Get-Sha256 $to) -ne (Get-Sha256 (Join-Path $src $rel))) { throw "copy verification failed: $rel" }
        $record.files += $rel
    }
    New-Item -ItemType Directory -Path (Join-Path $game 'Mods\WOLFMANTrainingTools\Data') -Force | Out-Null
    $modsTxt = Join-Path $game 'Mods\mods.txt'
    if (!(Test-Path -LiteralPath $modsTxt)) {
        Set-Content -LiteralPath $modsTxt -Value "WOLFMANTrainingTools : 1`r`nWolfmanModeDiagnostic : 1" -Encoding ASCII
        $record.modsTxtCreated = $true
        $record.files += 'Mods\mods.txt'
    }
} catch {
    Write-Host "Install failed: $_" -ForegroundColor Red
    Write-Host 'Restoring the previous state...' -ForegroundColor Yellow
    foreach ($rel in $record.files) { $b = Join-Path $bk $rel; $t = Join-Path $game $rel; if (Test-Path -LiteralPath $b) { Copy-Item -LiteralPath $b -Destination $t -Force } elseif (Test-Path -LiteralPath $t) { Remove-Item -LiteralPath $t -Force } }
    Write-Host "Previous files restored from $bk" -ForegroundColor Yellow
    exit 1
}
$record | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $game 'Mods\WOLFMANTrainingTools\Data\WOLFMAN_INSTALL.json') -Encoding UTF8
$record | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $bk 'WOLFMAN_INSTALL.json') -Encoding UTF8

Write-Host "`nWOLFMAN Training Tools V$WolfmanVersion installed and verified." -ForegroundColor Green
Write-Host 'Start the game, open Training Mode (offline), then press F1 (Frame Meter) and F2 (menu).' -ForegroundColor Cyan
Write-Host 'To remove it: Uninstall.bat' -ForegroundColor Cyan
