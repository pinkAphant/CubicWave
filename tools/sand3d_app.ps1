# Starts the sand3d v6 model server (if it isn't already up) and the Sand3D app on port 3141.
#   cd D:\CubicWave
#   powershell -ExecutionPolicy Bypass -File tools\sand3d_app.ps1
# Required login (the Cloudflare tunnel points at this port):  $env:SAND3D_APP_AUTH = "nat:yourpassword"  before running.
param(
    [int]$Port = 3141,
    [string]$BindHost = "192.168.0.171",  # the address the Cloudflare tunnel sends traffic to
    [string]$LlamaServer = "D:\AI\llama-b13054-cuda12.4\llama-server.exe",
    [string]$Model = "D:\AI\gguf\sand3d-v6-qwen4-sft-only-Q4_K_M.gguf",
    [string]$CudaBin = "C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.8\bin"
)
$ErrorActionPreference = "Stop"
if (-not $env:SAND3D_APP_AUTH) { throw 'Set the login first: $env:SAND3D_APP_AUTH = "nat:yourpassword"' }
$Root = Split-Path -Parent $PSScriptRoot

function Test-ModelServer {
    try {
        (Invoke-WebRequest -UseBasicParsing -TimeoutSec 2 -Uri "http://127.0.0.1:8080/health").StatusCode -eq 200
    } catch {
        $false
    }
}

if (Test-ModelServer) {
    Write-Host "Model server already running on 8080."
} else {
    $env:PATH = "$CudaBin;$env:PATH"
    Start-Process -FilePath $LlamaServer -ArgumentList @(
        "-m", $Model,
        "--load-mode", "none", "--lazy-mode", "off",
        "-ot", "per_layer_token_embd=CPU", "--cpu-moe", "-ngl", "99",
        "-c", "8192", "-np", "1",
        "--host", "127.0.0.1", "--port", "8080", "--no-webui"
    )
    Write-Host "Loading the model (it gets its own window)..."
    $deadline = (Get-Date).AddMinutes(10)
    while (-not (Test-ModelServer)) {
        if ((Get-Date) -gt $deadline) { throw "Model server didn't report ready on http://127.0.0.1:8080/health within 10 minutes. Check its window." }
        Start-Sleep -Seconds 3
    }
    Write-Host "Model server ready."
}

$env:UV_CACHE_DIR = "D:\AI\caches\uv"
$env:HF_HOME = "D:\AI\caches\huggingface"
$env:SAND3D_APP_PORT = "$Port"
$env:SAND3D_APP_HOST = $BindHost
Set-Location $Root
Write-Host "App: http://${BindHost}:$Port"
uv run --with gradio --with "transformers>=5.26" --with torch --with xgrammar --with tiktoken --with sentencepiece `
    --with protobuf --with datasets --with peft --with trl --with huggingface_hub python tools\sand3d_app.py
