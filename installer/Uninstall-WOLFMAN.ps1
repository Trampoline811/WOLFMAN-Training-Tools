param([string]$GameDir = '', [switch]$RemoveUserData)
# WOLFMAN Training Tools V1.0.1 Official Release - uninstaller.
# Removes the WOLFMAN mod folders. If WOLFMAN installed UE4SS, removes it and puts back the files that were there before.
# Your Data folder (settings, personal setups, reports) is moved to Win64\WOLFMAN_UserData_<date> unless -RemoveUserData.
. (Join-Path $PSScriptRoot 'WolfmanCommon.ps1')
function Stop-Uninstall([string]$msg) { Write-Host "`n$msg" -ForegroundColor Red; Write-Host 'Nothing was changed.' -ForegroundColor Red; exit 1 }
Write-Host "WOLFMAN Training Tools V$WolfmanVersion - uninstaller" -ForegroundColor Cyan

$game = Find-KofGameDir $GameDir
if (!$game) {
    $typed = Read-Host 'KOF XV not found. Paste the game folder (THE KING OF FIGHTERS XV) or ...\KOFXV\Binaries\Win64'
    $game = Find-KofGameDir $typed.Trim('"', ' ')
    if (!$game) { Stop-Uninstall 'KOFXV-Win64-Shipping.exe was not found there.' }
}
Write-Host "Game folder: $game"
if (Test-KofRunning) { Stop-Uninstall 'Close THE KING OF FIGHTERS XV first.' }
$mod = Join-Path $game 'Mods\WOLFMANTrainingTools'
$recFile = Join-Path $mod 'Data\WOLFMAN_INSTALL.json'
$rec = $null
if (Test-Path -LiteralPath $recFile) { try { $rec = Get-Content -LiteralPath $recFile -Raw | ConvertFrom-Json } catch { $rec = $null } }
if (!$rec) {
    Write-Host 'No WOLFMAN install record found: only the WOLFMAN mod folders will be removed; UE4SS is left untouched.' -ForegroundColor Yellow
}
if (!(Confirm-Choice 'Uninstall WOLFMAN Training Tools?')) { Stop-Uninstall 'Uninstall cancelled.' }
$stamp = Get-Date -Format yyyyMMdd_HHmmss

# 1. user data (kept by default)
$data = Join-Path $mod 'Data'
if (Test-Path -LiteralPath $data) {
    if ($RemoveUserData) { Remove-Item -LiteralPath $data -Recurse -Force; Write-Host 'User data removed.' }
    else {
        $keep = Join-Path $game "WOLFMAN_UserData_$stamp"
        Move-Item -LiteralPath $data -Destination $keep
        Write-Host "Your settings, personal setups and reports were kept in: $keep" -ForegroundColor Green
    }
}

# 2. WOLFMAN mod folders (only these two exact folders under Mods)
foreach ($m in $ModFolders) {
    $t = Join-Path $game "Mods\$m"
    if ((Test-Path -LiteralPath $t) -and ((Split-Path (Split-Path $t)) -eq $game)) { Remove-Item -LiteralPath $t -Recurse -Force; Write-Host "Removed Mods\$m" }
}

# 3. UE4SS: only if WOLFMAN installed it; restore what was there before
if ($rec -and $rec.ue4ssInstalledByWolfman) {
    foreach ($f in $UE4SSFiles + 'UE4SS.log', 'imgui.ini') {
        $t = Join-Path $game $f
        if (Test-Path -LiteralPath $t) { Remove-Item -LiteralPath $t -Force }
    }
    if ($rec.ue4ssOriginalBackup) {
        foreach ($f in @($rec.ue4ssReplaced)) {
            $b = Join-Path $rec.ue4ssOriginalBackup $f
            if (Test-Path -LiteralPath $b) { Copy-Item -LiteralPath $b -Destination (Join-Path $game $f) -Force; Write-Host "Restored your previous $f" }
        }
    }
    if ($rec.modsTxtCreated) { $mt = Join-Path $game 'Mods\mods.txt'; if (Test-Path -LiteralPath $mt) { Remove-Item -LiteralPath $mt -Force } }
    $mods = Join-Path $game 'Mods'
    if ((Test-Path -LiteralPath $mods) -and !(Get-ChildItem -LiteralPath $mods -Force)) { Remove-Item -LiteralPath $mods -Force }
    Write-Host 'UE4SS (installed by WOLFMAN) removed.' -ForegroundColor Green
} else {
    Write-Host 'UE4SS was not installed by WOLFMAN: left in place.'
}

Write-Host "`nWOLFMAN Training Tools uninstalled." -ForegroundColor Green
Write-Host 'Install backups remain in Win64\WOLFMAN_Backups (delete them when you no longer need them).'
