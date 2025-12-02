# Script para descargar e instalar Poppler en Windows
# Poppler es necesario para pdf2image

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Instalador de Poppler" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Poppler es necesario para convertir PDFs a imagenes" -ForegroundColor Yellow
Write-Host ""

# URL de descarga de Poppler para Windows
$popplerUrl = "https://github.com/oschwartz10612/poppler-windows/releases/download/v24.08.0-0/Release-24.08.0-0.zip"
$downloadPath = "$env:TEMP\poppler-windows.zip"
$extractPath = "$env:LOCALAPPDATA\poppler"

Write-Host "Descargando Poppler..." -ForegroundColor Yellow
Write-Host "URL: $popplerUrl" -ForegroundColor Gray
Write-Host ""

try {
    # Descargar Poppler
    Invoke-WebRequest -Uri $popplerUrl -OutFile $downloadPath -UseBasicParsing
    Write-Host "Descarga completada" -ForegroundColor Green
    Write-Host ""
    
    # Extraer el archivo ZIP
    Write-Host "Extrayendo Poppler..." -ForegroundColor Yellow
    if (Test-Path $extractPath) {
        Remove-Item $extractPath -Recurse -Force
    }
    Expand-Archive -Path $downloadPath -DestinationPath $extractPath -Force
    
    # Buscar la carpeta con los binarios
    $binPath = Get-ChildItem -Path $extractPath -Recurse -Directory -Filter "Library" | Select-Object -First 1
    if ($binPath) {
        $binPath = Join-Path $binPath.FullName "bin"
    } else {
        # Intentar otra estructura
        $binPath = Get-ChildItem -Path $extractPath -Recurse -Filter "pdftoppm.exe" | Select-Object -First 1
        if ($binPath) {
            $binPath = $binPath.DirectoryName
        }
    }
    
    if ($binPath -and (Test-Path (Join-Path $binPath "pdftoppm.exe"))) {
        Write-Host ""
        Write-Host "========================================" -ForegroundColor Cyan
        Write-Host "Poppler instalado correctamente" -ForegroundColor Green
        Write-Host "========================================" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "Ubicacion: $binPath" -ForegroundColor White
        Write-Host ""
        Write-Host "IMPORTANTE:" -ForegroundColor Yellow
        Write-Host "1. Agrega esta ruta al PATH del sistema:" -ForegroundColor White
        Write-Host "   $binPath" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "2. O edita backend/main.py y configura la ruta manualmente" -ForegroundColor White
        Write-Host ""
        Write-Host "3. Reinicia tu terminal/IDE despues de agregar al PATH" -ForegroundColor White
        Write-Host ""
    } else {
        Write-Host "Error: No se pudo encontrar la carpeta bin de Poppler" -ForegroundColor Red
        Write-Host "Poppler se extrajo en: $extractPath" -ForegroundColor Yellow
        Write-Host "Busca manualmente la carpeta 'bin' y agrega su ruta al PATH" -ForegroundColor Yellow
    }
    
    # Limpiar archivo ZIP
    Remove-Item $downloadPath -Force
    
} catch {
    Write-Host "Error al descargar o instalar Poppler" -ForegroundColor Red
    Write-Host "Error: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "Alternativa: Descarga manualmente desde:" -ForegroundColor Yellow
    Write-Host "https://github.com/oschwartz10612/poppler-windows/releases" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "O usa Chocolatey: choco install poppler" -ForegroundColor Cyan
}

