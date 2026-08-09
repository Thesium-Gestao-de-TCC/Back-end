# Setup do Back-end: restore .NET (+ opcionalmente sobe o SQL do repo Database)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root

$dbRoot = Join-Path (Split-Path $root -Parent) 'Database'
$startSql = Join-Path $dbRoot 'scripts\start-sql.ps1'

if (Test-Path $startSql) {
  Write-Host "==> 1/2 SQL Server (repo Database)" -ForegroundColor Cyan
  & $startSql
} else {
  Write-Host "==> 1/2 SQL Server (pulado — pasta Database nao encontrada ao lado)" -ForegroundColor Yellow
  Write-Host "    Suba o SQL manualmente: cd ..\Database; .\scripts\start-sql.ps1"
}

Write-Host "==> 2/2 Backend restore" -ForegroundColor Cyan
dotnet restore OrientAI.sln

Write-Host ""
Write-Host "Setup ok. Em terminais separados:" -ForegroundColor Green
Write-Host "  Back-end:  .\scripts\run-api.ps1"
Write-Host "  Front-end: cd ..\Front-end; .\scripts\run-web.ps1"
Write-Host ""
Write-Host "API:  http://localhost:5049/swagger"
Write-Host "Web:  http://localhost:4200"
Write-Host "Login demo: coordenador@orientai.local / Coord@123"
