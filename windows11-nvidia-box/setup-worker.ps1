#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Bootstraps a Windows 11 + NVIDIA RTX 4070 Super (12 GB VRAM / 64 GB RAM) box
    as a Private-LAN AI worker (Ollama + ComfyUI + Kolmogorov LoRAs) for CubicWave.

.EXAMPLE
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    .\windows11-nvidia-box\setup-worker.ps1

.EXAMPLE
    .\windows11-nvidia-box\setup-worker.ps1 -SkipComfyUI
#>
[CmdletBinding()]
param(
    [string]$ComfyDir = "C:\AI\ComfyUI",
    [switch]$SkipComfyUI,
    [switch]$SkipModelPulls
)

$ErrorActionPreference = "Stop"

function Write-Step([string]$Msg) {
    Write-Host "`n==> $Msg" -ForegroundColor Cyan
}

function Refresh-Path {
    $machinePath = [Environment]::GetEnvironmentVariable("Path", "Machine")
    $userPath = [Environment]::GetEnvironmentVariable("Path", "User")
    $env:Path = "$machinePath;$userPath"
}

function Ensure-WingetPackage([string]$Id, [string]$CommandName) {
    if ($CommandName -and (Get-Command $CommandName -ErrorAction SilentlyContinue)) {
        Write-Host "  [ok] $CommandName already installed" -ForegroundColor Green
        return
    }
    Write-Host "  [install] winget install $Id ..." -ForegroundColor Yellow
    winget install --id $Id --exact --accept-package-agreements --accept-source-agreements --silent | Out-Host
    Refresh-Path
}

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Write-Host "CubicWave Windows 11 NVIDIA Worker Setup" -ForegroundColor Magenta
Write-Host "Repo root: $RepoRoot"

# 1. Hardware & GPU sanity check
Write-Step "1. Checking NVIDIA GPU & System RAM"
if (Get-Command nvidia-smi -ErrorAction SilentlyContinue) {
    nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader | Out-Host
} else {
    Write-Warning "nvidia-smi not found in PATH. Install latest NVIDIA Game Ready / Studio drivers first."
}
$totalRamGB = [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB, 1)
Write-Host "  System RAM: ${totalRamGB} GB"

# 2. Core CLI tooling
Write-Step "2. Ensuring Git, Python 3.12, uv, and Ollama"
Ensure-WingetPackage -Id "Git.Git" -CommandName "git"
Ensure-WingetPackage -Id "Python.Python.3.12" -CommandName "python"
Ensure-WingetPackage -Id "Astral.Uv" -CommandName "uv"
Ensure-WingetPackage -Id "Ollama.Ollama" -CommandName "ollama"

# Ensure Ollama default user install path is on PATH
$ollamaLocalBin = Join-Path $env:LOCALAPPDATA "Programs\Ollama"
if ((Test-Path $ollamaLocalBin) -and ($env:Path -notlike "*$ollamaLocalBin*")) {
    $env:Path = "$ollamaLocalBin;$env:Path"
}

# 3. Configure Ollama for Private LAN + 12 GB VRAM optimization
Write-Step "3. Configuring Ollama LAN & 12 GB VRAM environment variables"
$ollamaEnv = @{
    "OLLAMA_HOST"            = "0.0.0.0:11434"
    "OLLAMA_ORIGINS"         = "*"
    "OLLAMA_FLASH_ATTENTION" = "1"
    "OLLAMA_KV_CACHE_TYPE"   = "q8_0"
    "OLLAMA_KEEP_ALIVE"      = "15m"
}
foreach ($kv in $ollamaEnv.GetEnumerator()) {
    [Environment]::SetEnvironmentVariable($kv.Key, $kv.Value, "Machine")
    [Environment]::SetEnvironmentVariable($kv.Key, $kv.Value, "User")
    Set-Item -Path "Env:$($kv.Key)" -Value $kv.Value
    Write-Host "  Set $($kv.Key)=$($kv.Value)"
}

# 4. Windows Defender Firewall (Private LAN ONLY — never Public)
Write-Step "4. Opening Private-LAN firewall ports (11434 Ollama, 8188 ComfyUI, 8080 llama-server)"
$firewallRules = @(
    @{ Name = "CubicWave-Ollama-LAN";       Port = 11434 },
    @{ Name = "CubicWave-ComfyUI-LAN";      Port = 8188  },
    @{ Name = "CubicWave-LlamaServer-LAN";  Port = 8080  }
)
foreach ($rule in $firewallRules) {
    $existing = Get-NetFirewallRule -DisplayName $rule.Name -ErrorAction SilentlyContinue
    if ($existing) {
        Remove-NetFirewallRule -DisplayName $rule.Name
    }
    New-NetFirewallRule `
        -DisplayName $rule.Name `
        -Direction Inbound `
        -Action Allow `
        -Protocol TCP `
        -LocalPort $rule.Port `
        -Profile Private | Out-Null
    Write-Host "  [ok] Inbound TCP $($rule.Port) allowed on Private network ($($rule.Name))" -ForegroundColor Green
}

# 5. Restart Ollama so it binds 0.0.0.0:11434
Write-Step "5. Starting Ollama on 0.0.0.0:11434"
Get-Process -Name "ollama*" -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2
$ollamaExe = (Get-Command ollama -ErrorAction SilentlyContinue).Source
if (-not $ollamaExe) {
    $ollamaExe = Join-Path $ollamaLocalBin "ollama.exe"
}
if (Test-Path $ollamaExe) {
    Start-Process -FilePath $ollamaExe -ArgumentList "serve" -WindowStyle Hidden
    Start-Sleep -Seconds 3
    try {
        $ver = Invoke-RestMethod -Uri "http://127.0.0.1:11434/api/version" -TimeoutSec 5
        Write-Host "  [ok] Ollama serving (version: $($ver.version))" -ForegroundColor Green
    } catch {
        Write-Warning "Ollama did not answer on localhost:11434 yet. Check tray app or run 'ollama serve'."
    }
} else {
    Write-Warning "ollama.exe not found yet; open a fresh PowerShell after winget install completes."
}

# 6. Download paid Kolmogorov LoRA weights & flip keys for ComfyUI + Diffusers
Write-Step "6. Pulling Kolmogorov Krea 2 LoRAs & flipping fal keys -> ComfyUI / Diffusers"
$genScript = Join-Path $RepoRoot "tools\kolmogorov_generate.py"
$flipScript = Join-Path $RepoRoot "tools\flip_krea2_lora.py"
if (Test-Path $genScript) {
    Push-Location $RepoRoot
    try {
        python tools/kolmogorov_generate.py download-weights | Out-Host
        if (Test-Path $flipScript) {
            python tools/flip_krea2_lora.py --all | Out-Host
        }
    } finally {
        Pop-Location
    }
} else {
    Write-Warning "tools\kolmogorov_generate.py not found under $RepoRoot — skipping LoRA download."
}

# 7. Pull starter local coding & 3D models into Ollama
if (-not $SkipModelPulls) {
    Write-Step "7. Pulling starter models into Ollama (pass -SkipModelPulls to skip)"
    $models = @(
        "hf.co/mradermacher/Qwen3.5-4B-GLB-3D-Coder-GGUF:Q8_0",
        "qwen2.5-coder:14b",
        "nemotron-3.5-lightning"
    )
    foreach ($m in $models) {
        Write-Host "  [pull] ollama pull $m" -ForegroundColor Yellow
        try {
            & $ollamaExe pull $m | Out-Host
        } catch {
            Write-Warning "Failed pulling $m (tag may differ on your Ollama version; check 'ollama list' or pull qwen3-coder:30b)."
        }
    }
} else {
    Write-Step "7. Skipping Ollama model pulls (-SkipModelPulls)"
}

# 8. Optional ComfyUI CUDA setup + symlink Kolmogorov LoRAs
if (-not $SkipComfyUI) {
    Write-Step "8. Setting up ComfyUI (CUDA) at $ComfyDir"
    $parentDir = Split-Path -Parent $ComfyDir
    if (-not (Test-Path $parentDir)) {
        New-Item -ItemType Directory -Path $parentDir -Force | Out-Null
    }
    if (-not (Test-Path $ComfyDir)) {
        git clone https://github.com/comfyanonymous/ComfyUI.git $ComfyDir | Out-Host
    } else {
        Write-Host "  [ok] ComfyUI repo already exists at $ComfyDir" -ForegroundColor Green
    }

    Push-Location $ComfyDir
    try {
        if (-not (Test-Path ".venv")) {
            uv venv .venv --python 3.12 | Out-Host
        }
        $venvPy = Join-Path $ComfyDir ".venv\Scripts\python.exe"
        Write-Host "  [pip] Installing PyTorch CUDA + ComfyUI requirements via uv..." -ForegroundColor Yellow
        uv pip install --python $venvPy torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu126 | Out-Host
        uv pip install --python $venvPy -r requirements.txt | Out-Host

        # Copy ComfyUI-flipped Kolmogorov LoRAs (*_comfyui.safetensors) into ComfyUI\models\loras
        $srcLoras = Join-Path $RepoRoot "Kolmogorov-LoRA\local\loras"
        $dstLoras = Join-Path $ComfyDir "models\loras"
        New-Item -ItemType Directory -Path $dstLoras -Force | Out-Null
        if (Test-Path $srcLoras) {
            Get-ChildItem -Path $srcLoras -Filter "*_comfyui.safetensors" | ForEach-Object {
                $target = Join-Path $dstLoras $_.Name
                Copy-Item -Path $_.FullName -Destination $target -Force
                Write-Host "  [lora] Installed $($_.Name) -> $dstLoras" -ForegroundColor Green
            }
        }

        # Write one-click LAN launcher
        $launcher = Join-Path $ComfyDir "start-comfyui-lan.ps1"
        @"
Set-Location "$ComfyDir"
& "$venvPy" main.py --listen 0.0.0.0 --port 8188
"@ | Set-Content -Path $launcher -Encoding UTF8
        Write-Host "  [ok] Launcher written: $launcher" -ForegroundColor Green
    } finally {
        Pop-Location
    }
} else {
    Write-Step "8. Skipping ComfyUI setup (-SkipComfyUI)"
}

# 9. Print LAN summary for the Mac
Write-Step "9. LAN Endpoints Summary (Copy IP to Mac)"
$lanIps = Get-NetIPAddress -AddressFamily IPv4 |
    Where-Object { $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" -and $_.PrefixOrigin -ne "WellKnown" } |
    Select-Object -ExpandProperty IPAddress -Unique

foreach ($ip in $lanIps) {
    Write-Host "  LAN IP: $ip" -ForegroundColor Green
    Write-Host "    Ollama API : http://${ip}:11434/v1"
    Write-Host "    ComfyUI    : http://${ip}:8188"
}

Write-Host "`nDone! Next: open windows11-nvidia-box\handoff.md in Antigravity on this Windows PC to finish ComfyUI Krea 2 base model wiring & benchmark." -ForegroundColor Magenta
