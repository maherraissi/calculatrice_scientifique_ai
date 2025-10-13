# Lance la calculatrice en utilisant PowerShell qui gère mieux les caractères spéciaux
$scriptPath = Join-Path $PSScriptRoot "calculatrice_launcher.py"
& python $scriptPath

if ($LASTEXITCODE -ne 0) {
    Write-Host "Erreur lors du lancement de la calculatrice"
    pause
    exit 1
}