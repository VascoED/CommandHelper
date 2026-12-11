# Instalador online do Command Helper (Windows 10/11).
#
# Estratégia:
#   1. Tenta descarregar um binário de uma GitHub Release (PyInstaller, depois Nuitka).
#   2. Se não houver binário, descarrega o source code (zip) e instala via Python.
#   3. Instala o comando em %USERPROFILE%\.commandhelper\bin.
#
# Uso (PowerShell):
#   irm https://raw.githubusercontent.com/VascoED/CommandHelper/main/install.ps1 | iex
#   .\install.ps1 -Force
#   .\install.ps1 -Source
#   .\install.ps1 -NoPath
#   .\install.ps1 -Uninstall        # remove o comando e (opcionalmente) os dados

param(
    [switch]$Force,
    [switch]$Source,
    [switch]$NoPath,
    [switch]$Uninstall,
    [switch]$KeepData
)

$ErrorActionPreference = "Stop"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$Repo = "VascoED/CommandHelper"
$App = "chelper"
$AppHome = Join-Path $env:USERPROFILE ".commandhelper"
$BinDir = Join-Path $AppHome "bin"
$CommandsDir = Join-Path $AppHome "commands"
$CustomDir = Join-Path $AppHome "custom"
$SourceDir = Join-Path $AppHome "source"
$TmpDir = Join-Path $env:TEMP "chelper-install-$([guid]::NewGuid().ToString('N').Substring(0,8))"

foreach ($dir in @($AppHome, $BinDir, $CommandsDir, $CustomDir)) {
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
}
New-Item -ItemType Directory -Force -Path $TmpDir | Out-Null

function Log($msg) { Write-Host $msg }
function Fail($msg) { Write-Error $msg; exit 1 }

function Get-Arch {
    $a = $env:PROCESSOR_ARCHITECTURE
    if ($a -match "AMD64|x86_64") { return "x86_64" }
    if ($a -match "ARM64") { return "aarch64" }
    return $a.ToLower()
}

$Arch = Get-Arch
Log "[*] Plataforma detetada: windows-$Arch"

function Download-File($url, $out) {
    try {
        Invoke-WebRequest -Uri $url -OutFile $out -UseBasicParsing -TimeoutSec 120
        return (Test-Path $out) -and ((Get-Item $out).Length -gt 0)
    } catch {
        return $false
    }
}

# --- 1. Tentar binário de Release -------------------------------------------
function Install-Binary($tool) {
    $asset = "$App-windows-$Arch-$tool.zip"
    $url = "https://github.com/$Repo/releases/latest/download/$asset"
    $archive = Join-Path $TmpDir $asset
    Log "[*] A tentar binário ($tool): $asset"
    if (-not (Download-File $url $archive)) { return $false }

    $extract = Join-Path $TmpDir $tool
    New-Item -ItemType Directory -Force -Path $extract | Out-Null
    try {
        Expand-Archive -Path $archive -DestinationPath $extract -Force
    } catch {
        return $false
    }

    $binary = Get-ChildItem -Path $extract -Recurse -Filter "$App.exe" | Select-Object -First 1
    if (-not $binary) { return $false }

    Copy-Item -Path $binary.FullName -Destination (Join-Path $BinDir "$App.exe") -Force
    Log "[+] Binário instalado: $(Join-Path $BinDir "$App.exe")"
    Install-Bridges -Binary (Join-Path $BinDir "$App.exe")
    return $true
}

# Cria aliases (chelper + chelp) e pontes em pastas já no PATH da sessão.
function Install-Bridges($binary) {
    $aliases = @($App, "chelp")
    $targets = @($BinDir)
    $env:PATH -split ';' | ForEach-Object {
        $p = $_.Trim()
        if ($p -and (Test-Path $p) -and ($targets -notcontains $p)) { $targets += $p }
    }

    foreach ($dir in $targets) {
        $low = $dir.ToLower()
        # Não escrever em pastas geridas por outras aplicações.
        if ($low -match 'windowsapps|microsoft|programs|dockerdesktop|cursor|copilot-shim|\npm|\.cache') { continue }
        if ($low -notmatch 'python.{0,20}scripts|\.local\\bin|appdata|\.cargo\\bin|\.dotnet\\tools|\.bun\\bin|opencode|\\bin$') { continue }
        foreach ($alias in $aliases) {
            $link = Join-Path $dir "$alias.cmd"
            if ($dir -eq $BinDir) {
                # Na pasta principal usamos o próprio executável.
                $exe = Join-Path $BinDir "$App.exe"
                if (-not (Test-Path $exe)) { continue }
                Copy-Item -Path $exe -Destination (Join-Path $BinDir "$alias.exe") -Force -ErrorAction SilentlyContinue
            } else {
                $exePath = Join-Path $BinDir "$App.exe"
                @("@echo off", "`"$exePath`" %*") | Set-Content -Path $link -Encoding ASCII -ErrorAction SilentlyContinue
                Log "[+] Reconhecido já nesta sessão: $link"
            }
        }
    }
}

# --- 2. Fallback: source code ------------------------------------------------
function Install-Source {
    Log "[*] A descarregar source code do GitHub..."
    $archive = Join-Path $TmpDir "source.zip"
    $url = "https://github.com/$Repo/archive/refs/heads/main.zip"
    if (-not (Download-File $url $archive)) { Fail "Não foi possível descarregar o source code." }

    $extract = Join-Path $TmpDir "src"
    New-Item -ItemType Directory -Force -Path $extract | Out-Null
    Expand-Archive -Path $archive -DestinationPath $extract -Force
    $src = Get-ChildItem -Path $extract -Directory -Filter "CommandHelper-*" | Select-Object -First 1
    if (-not $src) { Fail "Estrutura de source inesperada." }

    if (Test-Path (Join-Path $src.FullName "data\commands")) {
        Copy-Item -Path (Join-Path $src.FullName "data\commands\*") -Destination $CommandsDir -Recurse -Force -ErrorAction SilentlyContinue
    }

    New-Item -ItemType Directory -Force -Path $SourceDir | Out-Null
    Copy-Item -Path (Join-Path $src.FullName "*") -Destination $SourceDir -Recurse -Force

    $launcher = Join-Path $BinDir "$App.cmd"
    @(
        "@echo off",
        "python ""$(Join-Path $SourceDir 'CommandHelper.py')"" %*"
    ) | Set-Content -Path $launcher -Encoding ASCII
    Copy-Item -Path $launcher -Destination (Join-Path $BinDir "chelp.cmd") -Force

    # Pontes em pastas já no PATH da sessão atual.
    $exeLauncher = $launcher
    $env:PATH -split ';' | ForEach-Object {
        $p = $_.Trim()
        if (-not $p -or -not (Test-Path $p)) { return }
        $low = $p.ToLower()
        if ($low -match 'windowsapps|microsoft|programs|dockerdesktop|cursor|copilot-shim|\npm|\.cache') { return }
        if ($low -notmatch 'python.{0,20}scripts|\.local\\bin|appdata|\.cargo\\bin|\.dotnet\\tools|\.bun\\bin|opencode|\\bin$') { return }
        foreach ($alias in @($App, "chelp")) {
            $bridge = Join-Path $p "$alias.cmd"
            @("@echo off", "`"$exeLauncher`" %*") | Set-Content -Path $bridge -Encoding ASCII -ErrorAction SilentlyContinue
        }
    }

    Log "[+] Instalado via source: $launcher"
    Log "[*] A configurar JSONs padrão com setup.py..."
    Push-Location $SourceDir
    try { python setup.py --no-wrapper } catch { Log "[!] setup.py falhou; JSONs locais já copiados." }
    Pop-Location
}

# --- PATH --------------------------------------------------------------------
function Add-ToPath {
    if ($NoPath) { return }
    $current = [Environment]::GetEnvironmentVariable("Path", "User")
    if ($current -and ($current -split ";" -contains $BinDir)) {
        Log "[+] $BinDir já está no PATH do utilizador."
        return
    }
    $new = if ($current) { "$current;$BinDir" } else { $BinDir }
    [Environment]::SetEnvironmentVariable("Path", $new, "User")
    $env:PATH += ";$BinDir"
    Log "[+] $BinDir adicionado ao PATH do utilizador."
}

# --- Desinstalação ------------------------------------------------------------
function Uninstall-App {
    Log "[*] A desinstalar o Command Helper..."

    $removed = $false
    # Remove na pasta principal e em todas as pastas do PATH atual.
    $targets = @($BinDir)
    $env:PATH -split ';' | ForEach-Object {
        $p = $_.Trim()
        if ($p -and (Test-Path $p) -and ($targets -notcontains $p)) { $targets += $p }
    }
    foreach ($dir in $targets) {
        foreach ($alias in @($App, "chelp")) {
            foreach ($ext in @(".exe", ".cmd")) {
                $target = Join-Path $dir "$alias$ext"
                if (Test-Path $target) {
                    Remove-Item -Path $target -Force -ErrorAction SilentlyContinue
                    Log "[+] Removido: $target"
                    $removed = $true
                }
            }
        }
    }

    if ($KeepData) {
        Log "[*] Dados mantidos (--KeepData): $AppHome"
    } else {
        $answer = Read-Host "Remover tambem os dados e comandos personalizados em $AppHome? [s/N]"
        if ($answer -match '^[sSyY]') {
            foreach ($folder in @($CommandsDir, $CustomDir, $SourceDir, $BinDir)) {
                if (Test-Path $folder) {
                    Remove-Item -Path $folder -Recurse -Force -ErrorAction SilentlyContinue
                }
            }
            if (Test-Path $AppHome) {
                Remove-Item -Path $AppHome -Recurse -Force -ErrorAction SilentlyContinue
            }
            Log "[+] Dados removidos: $AppHome"

            # Remove a entrada do PATH do utilizador.
            $current = [Environment]::GetEnvironmentVariable("Path", "User")
            if ($current) {
                $new = ($current -split ';' | Where-Object { $_ -ne $BinDir }) -join ';'
                [Environment]::SetEnvironmentVariable("Path", $new, "User")
                Log "[+] Entrada removida do PATH do utilizador."
            }
        } else {
            Log "[*] Dados mantidos: $AppHome"
        }
    }

    if (-not $removed) { Log "[*] Não havia comando instalado." }
    Log "[+] Desinstalação concluída."
}

# --- Execução ----------------------------------------------------------------
if ($Uninstall) {
    Uninstall-App
    Remove-Item -Recurse -Force $TmpDir -ErrorAction SilentlyContinue
    exit 0
}

if ($Force) {
    Remove-Item -Path (Join-Path $BinDir "$App.exe") -Force -ErrorAction SilentlyContinue
    Remove-Item -Path (Join-Path $BinDir "$App.cmd") -Force -ErrorAction SilentlyContinue
}

if (-not $Source) {
    if ((Install-Binary "pyinstaller") -or (Install-Binary "nuitka")) {
        Add-ToPath
        Log "[+] Instalação concluída (binário). Teste: $App --lista"
        Remove-Item -Recurse -Force $TmpDir -ErrorAction SilentlyContinue
        exit 0
    }
    Log "[*] Sem binário disponível na Release; a usar source code."
}

Install-Source
Add-ToPath
Log "[+] Instalação concluída (source). Teste: $App --lista"
Remove-Item -Recurse -Force $TmpDir -ErrorAction SilentlyContinue
