# Guía de Instalación para Windows

## Errores Comunes y Soluciones

### Error: "Tesseract is not installed or it's not in your PATH"

Este es el error más común. Tesseract OCR necesita estar instalado en tu sistema.

#### Solución 1: Instalar Tesseract con Chocolatey (Recomendado)

Si tienes Chocolatey instalado:

```powershell
choco install tesseract
```

#### Solución 2: Instalación Manual

1. Descarga el instalador desde: https://github.com/UB-Mannheim/tesseract/wiki
2. Ejecuta el instalador
3. Durante la instalación, **asegúrate de marcar la opción "Add to PATH"**
4. Si no lo marcaste, agrega manualmente:
   - `C:\Program Files\Tesseract-OCR` al PATH del sistema

#### Solución 3: Configurar la ruta manualmente

Si Tesseract está instalado pero no en el PATH, edita `backend/main.py`:

1. Abre `backend/main.py`
2. Busca las líneas 28-29 (cerca del inicio del archivo)
3. Descomenta y ajusta una de estas líneas según donde esté instalado:

```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
# O si está en Program Files (x86):
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe'
```

### Error: "pdf2image.exceptions.PDFInfoNotInstalledError"

Poppler no está instalado o no está en el PATH.

#### Solución 1: Instalar Poppler con Chocolatey

```powershell
choco install poppler
```

#### Solución 2: Instalación Manual

1. Descarga Poppler desde: http://blog.alivate.com.au/poppler-windows/
2. Extrae el archivo ZIP
3. Agrega la carpeta `bin` al PATH del sistema (ej: `C:\poppler\bin`)

### Verificar la Instalación

Ejecuta el script de verificación:

```powershell
cd backend
python verificar_instalacion.py
```

Este script te dirá exactamente qué falta instalar.

## Pasos Completos de Instalación

1. **Instalar Python 3.8+** (si no lo tienes)
   - Descarga desde: https://www.python.org/downloads/
   - Durante la instalación, marca "Add Python to PATH"

2. **Instalar Tesseract OCR**
   ```powershell
   choco install tesseract
   ```
   O descarga manualmente desde el link arriba

3. **Instalar Poppler**
   ```powershell
   choco install poppler
   ```
   O descarga manualmente desde el link arriba

4. **Crear entorno virtual (opcional pero recomendado)**
   ```powershell
   cd backend
   python -m venv venv
   venv\Scripts\activate
   ```

5. **Instalar dependencias de Python**
   ```powershell
   pip install -r requirements.txt
   ```

6. **Verificar instalación**
   ```powershell
   python verificar_instalacion.py
   ```

7. **Ejecutar el servidor**
   ```powershell
   python main.py
   ```

## Si sigues teniendo problemas

1. Asegúrate de que todas las herramientas estén en el PATH del sistema
2. Reinicia tu terminal/IDE después de instalar Tesseract y Poppler
3. Verifica que Python esté en el PATH: `python --version`
4. Si usas un entorno virtual, asegúrate de activarlo antes de ejecutar

