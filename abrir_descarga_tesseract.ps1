# Script para abrir la página de descarga de Tesseract OCR

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Instalacion de Tesseract OCR" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Abriendo la pagina de descarga en tu navegador..." -ForegroundColor Yellow
Write-Host ""

# Abrir la página de GitHub con las instrucciones
Start-Process "https://github.com/UB-Mannheim/tesseract/wiki"

Write-Host "INSTRUCCIONES:" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. En la pagina que se abrio, busca la seccion 'Latest Installer'" -ForegroundColor White
Write-Host "2. Descarga el archivo .exe mas reciente (tesseract-ocr-w64-setup-5.x.x.exe)" -ForegroundColor White
Write-Host "3. Ejecuta el instalador descargado" -ForegroundColor White
Write-Host ""
Write-Host "DURANTE LA INSTALACION:" -ForegroundColor Yellow
Write-Host "  - MARCA la opcion 'Add to PATH' (MUY IMPORTANTE)" -ForegroundColor Yellow
Write-Host "  - Instala el paquete de idioma espanol (spa)" -ForegroundColor Yellow
Write-Host ""
Write-Host "DESPUES DE INSTALAR:" -ForegroundColor Cyan
Write-Host "  1. Cierra completamente tu terminal/IDE" -ForegroundColor White
Write-Host "  2. Vuelve a abrir tu terminal/IDE" -ForegroundColor White
Write-Host "  3. Ejecuta: python backend/verificar_instalacion.py" -ForegroundColor White
Write-Host ""
Write-Host "Para mas detalles, consulta: GUIA_INSTALACION_TESSERACT.md" -ForegroundColor Gray
Write-Host ""

