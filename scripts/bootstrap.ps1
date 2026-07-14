$ErrorActionPreference = "Stop"

Write-Host "Bootstrapping AlgoX AI repository..."

if (-not (Get-Command pnpm -ErrorAction SilentlyContinue)) {
  Write-Host "pnpm not found. Enable Corepack or install pnpm before running Node setup."
} else {
  pnpm install
}

if (-not (Test-Path ".venv")) {
  python -m venv .venv
}

Write-Host "Bootstrap complete."

