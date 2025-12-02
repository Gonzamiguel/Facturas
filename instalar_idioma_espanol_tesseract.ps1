# Script para descargar e instalar el paquete de idioma español para Tesseract

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Instalador de Idioma Espanol para Tesseract" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# URL del paquete de idioma español
$spaUrl = "https://github.com/tesseract-ocr/tessdata/raw/main/spa.traineddata"
$tessdataPath = "C:\Program Files\Tesseract-OCR\tessdata"

Write-Host "Verificando ubicacion de Tesseract..." -ForegroundColor Yellow

# Verificar que Tesseract esté instalado
if (-not (Test-Path $tessdataPath)) {
    Write-Host "Error: No se encontro Tesseract en la ubicacion esperada" -ForegroundColor Red
    Write-Host "Ubicacion buscada: $tessdataPath" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Por favor, verifica donde esta instalado Tesseract" -ForegroundColor Yellow
    exit 1
}

Write-Host "Ubicacion encontrada: $tessdataPath" -ForegroundColor Green
Write-Host ""

# Verificar si ya existe
$spaFile = Join-Path $tessdataPath "spa.traineddata"
if (Test-Path $spaFile) {
    Write-Host "El paquete de idioma espanol ya esta instalado" -ForegroundColor Green
    Write-Host "Ubicacion: $spaFile" -ForegroundColor Gray
    exit 0
}

Write-Host "Descargando paquete de idioma espanol..." -ForegroundColor Yellow
Write-Host "URL: $spaUrl" -ForegroundColor Gray
Write-Host ""

try {
    # Descargar primero a una ubicación temporal
    $tempFile = Join-Path $env:TEMP "spa.traineddata"
    Write-Host "Descargando a ubicacion temporal..." -ForegroundColor Yellow
    Invoke-WebRequest -Uri $spaUrl -OutFile $tempFile -UseBasicParsing
    
    Write-Host "Descarga completada" -ForegroundColor Green
    Write-Host ""
    
    # Intentar copiar a la ubicación final
    $outputFile = Join-Path $tessdataPath "spa.traineddata"
    Write-Host "Copiando archivo a Tesseract..." -ForegroundColor Yellow
    
    try {
        Copy-Item -Path $tempFile -Destination $outputFile -Force
        Write-Host "Archivo copiado exitosamente" -ForegroundColor Green
    } catch {
        Write-Host ""
        Write-Host "No se pudo copiar automaticamente (se requieren permisos de administrador)" -ForegroundColor Yellow
        Write-Host ""
        Write-Host "INSTRUCCIONES MANUALES:" -ForegroundColor Cyan
        Write-Host "1. El archivo se descargo en: $tempFile" -ForegroundColor White
        Write-Host "2. Copia manualmente el archivo a: $outputFile" -ForegroundColor White
        Write-Host "3. O ejecuta PowerShell como Administrador y vuelve a ejecutar este script" -ForegroundColor White
        Write-Host ""
        Remove-Item $tempFile -Force
        exit 0
    }
    
    if (Test-Path $outputFile) {
        $fileSize = (Get-Item $outputFile).Length / 1MB
        Write-Host ""
        Write-Host "========================================" -ForegroundColor Cyan
        Write-Host "Instalacion completada exitosamente" -ForegroundColor Green
        Write-Host "========================================" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "Archivo instalado: $outputFile" -ForegroundColor White
        Write-Host "Tamanio: $([math]::Round($fileSize, 2)) MB" -ForegroundColor White
        Write-Host ""
        Write-Host "El idioma espanol ya esta disponible para usar" -ForegroundColor Green
        Write-Host ""
    } else {
        Write-Host "Error: El archivo no se descargo correctamente" -ForegroundColor Red
    }
    
} catch {
    Write-Host "Error al descargar el paquete de idioma" -ForegroundColor Red
    Write-Host "Error: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "Alternativa manual:" -ForegroundColor Yellow
    Write-Host "1. Descarga spa.traineddata desde:" -ForegroundColor White
    Write-Host "   https://github.com/tesseract-ocr/tessdata/raw/main/spa.traineddata" -ForegroundColor Cyan
    Write-Host "2. Copia el archivo a: $tessdataPath" -ForegroundColor White
}

