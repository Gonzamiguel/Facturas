# Guía de Instalación de Tesseract OCR para Windows

## Método Recomendado: Descarga Manual

### Paso 1: Descargar Tesseract

1. Ve a la página oficial de Tesseract para Windows:
   **https://github.com/UB-Mannheim/tesseract/wiki**

2. Busca la sección "Latest Installer" y descarga el archivo `.exe` más reciente
   - Busca algo como: `tesseract-ocr-w64-setup-5.x.x.exe` (para Windows 64-bit)
   - O `tesseract-ocr-w32-setup-5.x.x.exe` (para Windows 32-bit)

### Paso 2: Instalar Tesseract

1. **Ejecuta el instalador** que descargaste
2. **IMPORTANTE**: Durante la instalación, **MARCA la casilla "Add to PATH"**
   - Esto es crucial para que Python pueda encontrar Tesseract
3. Selecciona la ubicación de instalación (por defecto: `C:\Program Files\Tesseract-OCR`)
4. En la selección de componentes:
   - ✅ Acepta todos los componentes base
   - ✅ **Especialmente importante**: Instala el paquete de idioma **español (spa)**
5. Completa la instalación

### Paso 3: Verificar la Instalación

1. **Cierra completamente** tu terminal/IDE (Cursor, PowerShell, etc.)
2. **Vuelve a abrir** tu terminal/IDE
3. Ejecuta el script de verificación:

```powershell
python backend/verificar_instalacion.py
```

Deberías ver:
```
✓ Tesseract OCR - Versión X.X.X encontrada
```

### Paso 4: Si Tesseract no está en el PATH

Si después de instalar y reiniciar, el script de verificación aún muestra un error, puedes configurar la ruta manualmente:

1. Abre `backend/main.py`
2. Busca las líneas 28-29 (cerca del inicio)
3. Descomenta y ajusta una de estas líneas según donde instalaste Tesseract:

```python
# Si instalaste en la ubicación por defecto:
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# O si instalaste en Program Files (x86):
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'
```

## Verificar que Todo Funciona

Después de instalar Tesseract y reiniciar tu terminal/IDE:

```powershell
# Verificar instalación
python backend/verificar_instalacion.py

# Si todo está bien, ejecutar el servidor
cd backend
python main.py
```

Deberías ver:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

## Solución de Problemas

### Error: "Tesseract is not installed or it's not in your PATH"

**Solución 1**: Reinicia tu terminal/IDE completamente

**Solución 2**: Verifica que Tesseract esté en el PATH:
```powershell
tesseract --version
```
Si esto funciona, el problema es que tu IDE no ha recargado el PATH.

**Solución 3**: Configura la ruta manualmente en `main.py` (ver Paso 4 arriba)

### Error: "No module named 'pytesseract'"

Instala pytesseract:
```powershell
pip install pytesseract
```

### El OCR no reconoce texto en español

Asegúrate de haber instalado el paquete de idioma español durante la instalación de Tesseract. Si no lo hiciste:

1. Ejecuta el instalador de Tesseract nuevamente
2. Selecciona "Modify"
3. Marca el paquete de idioma español (spa)
4. Completa la instalación

