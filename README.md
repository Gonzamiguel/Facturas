# Procesador de PDFs Escaneados

Aplicación web para procesar múltiples documentos PDF escaneados, extraer información estructurada mediante OCR y consolidar los datos en un archivo Excel.

## 🚀 Características

- **Carga múltiple de PDFs**: Sube varios archivos PDF escaneados simultáneamente
- **OCR con Tesseract**: Extracción de texto de documentos escaneados
- **Extracción estructurada**: Identifica automáticamente:
  - Razón social del emisor y receptor
  - Números de documento (facturas, órdenes, etc.)
  - Fechas de emisión y vencimiento
  - Montos totales y subtotales
  - Detalles de items (cuando están disponibles)
- **Exportación a Excel**: Consolida toda la información en un único archivo .xlsx

## 📋 Requisitos Previos

### Backend (Python)
- Python 3.8 o superior
- Tesseract OCR instalado en el sistema
  - **Windows**: Descargar desde [GitHub Tesseract](https://github.com/UB-Mannheim/tesseract/wiki) o usar `choco install tesseract`
  - **Linux**: `sudo apt-get install tesseract-ocr` (Ubuntu/Debian) o `sudo yum install tesseract` (CentOS/RHEL)
  - **macOS**: `brew install tesseract`
- Poppler (para pdf2image)
  - **Windows**: Descargar desde [Poppler Windows](http://blog.alivate.com.au/poppler-windows/) o usar `choco install poppler`
  - **Linux**: `sudo apt-get install poppler-utils`
  - **macOS**: `brew install poppler`

### Frontend (React)
- Node.js 14 o superior
- npm o yarn

## 🛠️ Instalación

### 1. Backend

```bash
# Navegar al directorio del backend
cd backend

# Crear entorno virtual (recomendado)
python -m venv venv

# Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

**Configuración de Tesseract (si es necesario):**

Si Tesseract no está en el PATH, edita `backend/main.py` y descomenta/ajusta la línea:

```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'  # Windows
# o
pytesseract.pytesseract.tesseract_cmd = '/usr/bin/tesseract'  # Linux
```

### 2. Frontend

```bash
# Navegar al directorio del frontend
cd frontend

# Instalar dependencias
npm install
```

## 🚀 Ejecución

### Backend

```bash
cd backend
# Asegúrate de tener el entorno virtual activado
python main.py
```

El servidor estará disponible en `http://localhost:8000`

### Frontend

```bash
cd frontend
npm start
```

La aplicación se abrirá automáticamente en `http://localhost:3000`

## 📖 Uso

1. Abre la aplicación en tu navegador
2. Haz clic en "Selecciona archivos PDF" y elige uno o más archivos PDF escaneados
3. Revisa la lista de archivos seleccionados
4. Haz clic en "Procesar y Descargar Excel"
5. Espera a que se complete el procesamiento (puede tardar varios minutos)
6. El archivo Excel se descargará automáticamente con toda la información extraída

## 📁 Estructura del Proyecto

```
PyContable/
├── backend/
│   ├── main.py              # API FastAPI con lógica de procesamiento
│   └── requirements.txt     # Dependencias de Python
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.jsx          # Componente principal de React
│   │   ├── App.css          # Estilos de la aplicación
│   │   ├── index.jsx        # Punto de entrada de React
│   │   └── index.css         # Estilos globales
│   └── package.json         # Dependencias de Node.js
└── README.md
```

## 🔧 Configuración Avanzada

### Cambiar el idioma de OCR

En `backend/main.py`, modifica la línea:

```python
text = pytesseract.image_to_string(image, lang='spa')  # 'spa' para español
```

Para usar múltiples idiomas: `lang='spa+eng'`

**Nota**: Necesitas tener instalados los paquetes de idioma de Tesseract:
- Windows: Descargar desde [Tesseract Language Data](https://github.com/tesseract-ocr/tessdata)
- Linux: `sudo apt-get install tesseract-ocr-spa`
- macOS: `brew install tesseract-lang`

### Personalizar la extracción de datos

Edita la función `extract_structured_data()` en `backend/main.py` para ajustar los patrones RegEx según tus necesidades específicas.

### Cambiar el puerto del backend

En `backend/main.py`, modifica:

```python
uvicorn.run(app, host="0.0.0.0", port=8000)  # Cambia 8000 por el puerto deseado
```

Y actualiza `API_URL` en `frontend/src/App.jsx` o crea un archivo `.env`:

```env
REACT_APP_API_URL=http://localhost:8000
```

## 🐛 Solución de Problemas

### Error: "TesseractNotFoundError"
- Asegúrate de que Tesseract esté instalado y en el PATH
- O configura la ruta manualmente en `main.py`

### Error: "pdf2image.exceptions.PDFInfoNotInstalledError"
- Instala Poppler y asegúrate de que esté en el PATH

### El OCR no extrae texto correctamente
- Verifica que los PDFs sean realmente escaneados (imágenes), no PDFs de texto
- Asegúrate de tener instalado el paquete de idioma correcto para Tesseract
- Considera mejorar la calidad de las imágenes antes del escaneo

### Error de CORS en el frontend
- Verifica que la URL del backend en `frontend/src/App.jsx` sea correcta
- Asegúrate de que el backend esté corriendo

## 📝 Notas

- El procesamiento puede ser lento dependiendo del número y tamaño de los archivos
- La calidad de la extracción depende de la calidad del escaneo original
- Los patrones RegEx pueden necesitar ajustes según el formato específico de tus documentos

## 🔄 Mejoras Futuras

- Integración con `pdfplumber` o `tabula-py` para mejor extracción de tablas
- Soporte para más tipos de documentos
- Interfaz para previsualizar el texto extraído antes de generar el Excel
- Opción de configurar patrones de extracción personalizados desde la UI
- Procesamiento asíncrono con notificaciones en tiempo real

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso personal y comercial.

