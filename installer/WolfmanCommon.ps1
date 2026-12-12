# WOLFMAN Training Tools V1.0.1 Official Release - shared installer helpers (read-only functions).
$ErrorActionPreference = 'Stop'
$WolfmanVersion = '1.0.1'
$KofExe = 'KOFXV-Win64-Shipping.exe'
$KofPeTimestamp = 0x6A7DC969          # KOF XV v2.52 (Steam), the build WOLFMAN V1.0.1 Official Release was made for
$UE4SSFiles = 'dwmapi.dll', 'UE4SS.dll', 'UE4SS-settings.ini'
$ModFolders = 'WOLFMANTrainingTools', 'WolfmanModeDiagnostic'

function Get-Sha256([string]$p) { if (Test-Path -LiteralPath $p -PathType Leaf) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash } }

function Find-KofGameDir([string]$GameDir = '') {
    # Returns ...\THE KING OF FIGHTERS XV\KOFXV\Binaries\Win64 (the folder that holds KOFXV-Win64-Shipping.exe).
    $rel = 'steamapps\common\THE KING OF FIGHTERS XV\KOFXV\Binaries\Win64'
    $cands = New-Object System.Collections.Generic.List[string]
    if ($GameDir) {
        $cands.Add($GameDir)
        $cands.Add((Join-Path $GameDir 'KOFXV\Binaries\Win64'))          # game root given
    }
    $steam = @()
    foreach ($k in 'HKCU:\Software\Valve\Steam', 'HKLM:\SOFTWARE\WOW6432Node\Valve\Steam', 'HKLM:\SOFTWARE\Valve\Steam') {
        $p = Get-ItemProperty -Path $k -ErrorAction SilentlyContinue
        foreach ($v in @($p.SteamPath, $p.InstallPath)) { if ($v) { $steam += ($v -replace '/', '\') } }
    }
    foreach ($s in ($steam | Select-Object -Unique)) {
        $cands.Add((Join-Path $s $rel))
        $vdf = Join-Path $s 'steamapps\libraryfolders.vdf'
        if (Test-Path -LiteralPath $vdf) {
            foreach ($m in [regex]::Matches((Get-Content -LiteralPath $vdf -Raw), '"path"\s+"([^"]+)"')) {
                $cands.Add((Join-Path ($m.Groups[1].Value -replace '\\\\', '\') $rel))
            }
        }
    }
    foreach ($c in $cands) {
        if ($c -and (Test-Path -LiteralPath (Join-Path $c $KofExe) -PathType Leaf)) { return (Resolve-Path -LiteralPath $c).Path }
    }
    return $null
}

function Get-PeTimestamp([string]$exe) {
    $fs = [IO.File]::OpenRead($exe)
    try {
        $buf = New-Object byte[] 4096; [void]$fs.Read($buf, 0, $buf.Length)
        $pe = [BitConverter]::ToInt32($buf, 0x3C)
        return [BitConverter]::ToUInt32($buf, $pe + 8)
    } finally { $fs.Dispose() }
}

function Test-VcRuntime {
    $sys = [Environment]::GetFolderPath('System')     # 64-bit System32 when run from 64-bit PowerShell
    $missing = 'msvcp140.dll', 'vcruntime140.dll', 'vcruntime140_1.dll' | Where-Object { !(Test-Path -LiteralPath (Join-Path $sys $_)) }
    return @($missing)
}

function Test-KofRunning { [bool](Get-Process -Name 'KOFXV*' -ErrorAction SilentlyContinue) }

function Read-Manifest([string]$file) {
    Get-Content -LiteralPath $file | Where-Object { $_.Trim() -and !$_.StartsWith('#') } | ForEach-Object {
        $h, $r = $_.Trim() -split '\s\s', 2
        [pscustomobject]@{ Hash = $h.ToUpper(); Rel = $r.Trim() }
    }
}

function Confirm-Choice([string]$question) {
    $a = Read-Host "$question [Y/N]"
    return ($a -match '^(y|yes|o|oui)$')
}
