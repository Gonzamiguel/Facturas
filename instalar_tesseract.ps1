# Script para descargar e instalar Tesseract OCR en Windows
# Este script descarga el instalador y te guía en la instalación

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Instalador de Tesseract OCR" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# URL del instalador de Tesseract para Windows
$tesseractUrl = "https://digi.bib.uni-mannheim.de/tesseract/tesseract-ocr-w64-setup-5.4.0.20240605.exe"
$installerPath = "$env:TEMP\tesseract-installer.exe"

Write-Host "Descargando Tesseract OCR..." -ForegroundColor Yellow
Write-Host "URL: $tesseractUrl" -ForegroundColor Gray
Write-Host ""

try {
    # Descargar el instalador
    Invoke-WebRequest -Uri $tesseractUrl -OutFile $installerPath -UseBasicParsing
    Write-Host "Descarga completada" -ForegroundColor Green
    Write-Host ""
    
    Write-Host "Iniciando instalador..." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "INSTRUCCIONES IMPORTANTES:" -ForegroundColor Cyan
    Write-Host "1. Durante la instalacion, MARCA la opcion 'Add to PATH'" -ForegroundColor Yellow
    Write-Host "2. Selecciona 'Install for all users' si tienes permisos de administrador" -ForegroundColor Yellow
    Write-Host "3. Acepta todos los componentes (incluyendo los idiomas)" -ForegroundColor Yellow
    Write-Host "4. Recomendado: Instala el paquete de idioma espanol (spa)" -ForegroundColor Yellow
    Write-Host ""
    
    # Ejecutar el instalador
    Start-Process -FilePath $installerPath -Wait
    
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "Instalacion completada" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "IMPORTANTE:" -ForegroundColor Yellow
    Write-Host "- Cierra y vuelve a abrir tu terminal/IDE" -ForegroundColor White
    Write-Host "- Luego ejecuta: python backend/verificar_instalacion.py" -ForegroundColor White
    Write-Host ""
    
} catch {
    Write-Host "Error al descargar o instalar Tesseract" -ForegroundColor Red
    Write-Host "Error: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "Alternativa: Descarga manualmente desde:" -ForegroundColor Yellow
    Write-Host "https://github.com/UB-Mannheim/tesseract/wiki" -ForegroundColor Cyan
}
