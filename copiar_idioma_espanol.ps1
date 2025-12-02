# Script para abrir el explorador y facilitar la copia del idioma español

$tempFile = "$env:TEMP\spa.traineddata"
$targetPath = "C:\Program Files\Tesseract-OCR\tessdata\spa.traineddata"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Instalacion Manual de Idioma Espanol" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

if (-not (Test-Path $tempFile)) {
    Write-Host "El archivo no se encuentra en la ubicacion temporal." -ForegroundColor Red
    Write-Host "Ejecuta primero: instalar_idioma_espanol_tesseract.ps1" -ForegroundColor Yellow
    exit 1
}

Write-Host "Archivo descargado encontrado: $tempFile" -ForegroundColor Green
Write-Host ""
Write-Host "INSTRUCCIONES:" -ForegroundColor Cyan
Write-Host "1. Se abrira el explorador de archivos en la ubicacion del archivo descargado" -ForegroundColor White
Write-Host "2. Copia el archivo 'spa.traineddata'" -ForegroundColor White
Write-Host "3. Navega a: C:\Program Files\Tesseract-OCR\tessdata\" -ForegroundColor White
Write-Host "4. Pega el archivo alli" -ForegroundColor White
Write-Host ""
Write-Host "O ejecuta PowerShell como Administrador y ejecuta:" -ForegroundColor Yellow
Write-Host "  Copy-Item '$tempFile' -Destination '$targetPath' -Force" -ForegroundColor Cyan
Write-Host ""

# Abrir el explorador en la ubicación del archivo
Start-Process explorer.exe -ArgumentList "/select,`"$tempFile`""

Write-Host "Explorador de archivos abierto. Sigue las instrucciones arriba." -ForegroundColor Green
Write-Host ""

