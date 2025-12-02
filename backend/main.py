from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
import pytesseract
import pdf2image
import pandas as pd
import re
import os
import io
from typing import List
from datetime import datetime
import tempfile

app = FastAPI(title="Procesador de PDFs Escaneados")

# Configurar CORS para permitir requests desde React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers comunes
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configurar pytesseract (ajustar según tu sistema)
# Configuración automática para Windows - detecta la ubicación común
import platform
if platform.system() == 'Windows':
    # Intentar ubicaciones comunes de Tesseract en Windows
    possible_paths = [
        r'C:\Program Files\Tesseract-OCR\tesseract.exe',
        r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
    ]
    
    tesseract_found = False
    for path in possible_paths:
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            tesseract_found = True
            break
    
    # Si no se encuentra en las rutas comunes, intentar usar el PATH
    if not tesseract_found:
        try:
            pytesseract.get_tesseract_version()
            tesseract_found = True
        except Exception:
            pass

# Verificar que Tesseract esté disponible al iniciar
try:
    version = pytesseract.get_tesseract_version()
    print(f"✓ Tesseract OCR {version} detectado y configurado correctamente")
except Exception as e:
    print("⚠ ADVERTENCIA: Tesseract OCR no está instalado o no está en el PATH.")
    print("   Instala Tesseract desde: https://github.com/UB-Mannheim/tesseract/wiki")
    print("   O configura la ruta manualmente en main.py")
    print(f"   Error: {str(e)}")


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extrae texto de un PDF usando OCR."""
    try:
        # Configurar Poppler si está en ubicaciones comunes de Windows
        poppler_path = None
        if platform.system() == 'Windows':
            local_app_data = os.environ.get('LOCALAPPDATA', '')
            possible_poppler_paths = [
                r'C:\Program Files\poppler\bin',
                r'C:\Program Files (x86)\poppler\bin',
            ]
            
            # Buscar en LOCALAPPDATA con diferentes estructuras de carpetas
            if local_app_data:
                poppler_base = os.path.join(local_app_data, 'poppler')
                if os.path.exists(poppler_base):
                    # Buscar en subcarpetas (puede haber poppler-24.08.0, etc.)
                    for item in os.listdir(poppler_base):
                        item_path = os.path.join(poppler_base, item)
                        if os.path.isdir(item_path):
                            # Intentar Library\bin
                            lib_bin = os.path.join(item_path, 'Library', 'bin')
                            if os.path.exists(lib_bin) and os.path.exists(os.path.join(lib_bin, 'pdftoppm.exe')):
                                possible_poppler_paths.append(lib_bin)
                            # Intentar bin directamente
                            bin_path = os.path.join(item_path, 'bin')
                            if os.path.exists(bin_path) and os.path.exists(os.path.join(bin_path, 'pdftoppm.exe')):
                                possible_poppler_paths.append(bin_path)
                    # También buscar directamente en poppler\Library\bin
                    lib_bin_direct = os.path.join(poppler_base, 'Library', 'bin')
                    if os.path.exists(lib_bin_direct):
                        possible_poppler_paths.append(lib_bin_direct)
                    # Y poppler\bin
                    bin_direct = os.path.join(poppler_base, 'bin')
                    if os.path.exists(bin_direct):
                        possible_poppler_paths.append(bin_direct)
            
            for path in possible_poppler_paths:
                if path and os.path.exists(path) and os.path.exists(os.path.join(path, 'pdftoppm.exe')):
                    poppler_path = path
                    break
        
        # Convertir PDF a imágenes
        if poppler_path:
            images = pdf2image.convert_from_path(pdf_path, poppler_path=poppler_path)
        else:
            images = pdf2image.convert_from_path(pdf_path)
        
        full_text = ""
        
        for image in images:
            # Realizar OCR en cada página
            # Intentar usar español primero, luego inglés como fallback
            text = ""
            try:
                # Intentar español primero
                text = pytesseract.image_to_string(image, lang='spa')
                print("  ✓ OCR realizado con idioma español")
            except Exception as e:
                # Si falla español, intentar inglés
                try:
                    text = pytesseract.image_to_string(image, lang='eng')
                    print(f"  ⚠ OCR realizado con idioma inglés (español no disponible: {str(e)})")
                except Exception:
                    # Último recurso: sin especificar idioma
                    text = pytesseract.image_to_string(image)
                    print("  ⚠ OCR realizado sin especificar idioma")
            full_text += text + "\n"
        
        return full_text
    except Exception as e:
        error_msg = str(e)
        if 'poppler' in error_msg.lower() or 'pdfinfo' in error_msg.lower():
            raise Exception(
                f"Error: Poppler no está instalado o no está en el PATH.\n"
                f"Instala Poppler desde: https://github.com/oschwartz10612/poppler-windows/releases\n"
                f"O ejecuta: python instalar_poppler.ps1\n"
                f"Error original: {error_msg}"
            )
        raise Exception(f"Error al procesar PDF: {error_msg}")


def extract_structured_data(text: str) -> dict:
    """Extrae información estructurada del texto usando RegEx y reglas de parsing."""
    data = {
        "razon_social_emisor": "",
        "razon_social_receptor": "",
        "numero_documento": "",
        "fecha_emision": "",
        "fecha_vencimiento": "",
        "monto_total": "",
        "subtotal": "",
        "items_detalle": ""
    }
    
    # Patrones RegEx para extracción
    patterns = {
        "fecha": [
            r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}',
            r'\d{1,2}\s+(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)\s+\d{4}',
        ],
        "numero_factura": [
            r'(?:factura|invoice|n[úu]mero|n[°º]|#)\s*:?\s*([A-Z0-9-]+)',
            r'F[A-Z]{0,2}-?\d{4,}',
        ],
        "monto_total": [
            r'(?:total|importe\s+total|monto\s+total)\s*:?\s*\$?\s*([\d.,]+)',
            r'\$\s*([\d.,]+)\s*(?:total|final)',
        ],
        "subtotal": [
            r'(?:subtotal|sub\s+total)\s*:?\s*\$?\s*([\d.,]+)',
        ],
        "razon_social": [
            r'(?:raz[óo]n\s+social|denominaci[óo]n|empresa|cliente|proveedor)\s*:?\s*([A-ZÁÉÍÓÚÑ][A-ZÁÉÍÓÚÑ\s&.,-]+)',
        ],
    }
    
    # Extraer fechas
    fecha_matches = []
    for pattern in patterns["fecha"]:
        matches = re.findall(pattern, text, re.IGNORECASE)
        fecha_matches.extend(matches)
    
    if fecha_matches:
        data["fecha_emision"] = fecha_matches[0] if len(fecha_matches) > 0 else ""
        data["fecha_vencimiento"] = fecha_matches[1] if len(fecha_matches) > 1 else ""
    
    # Extraer número de documento
    for pattern in patterns["numero_factura"]:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["numero_documento"] = match.group(1) if match.groups() else match.group(0)
            break
    
    # Extraer monto total
    for pattern in patterns["monto_total"]:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["monto_total"] = match.group(1) if match.groups() else match.group(0)
            break
    
    # Extraer subtotal
    for pattern in patterns["subtotal"]:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data["subtotal"] = match.group(1) if match.groups() else match.group(0)
            break
    
    # Extraer razón social (buscar en líneas específicas)
    lines = text.split('\n')
    for i, line in enumerate(lines):
        if any(keyword in line.lower() for keyword in ['razón social', 'denominación', 'emisor', 'remitente']):
            if i + 1 < len(lines):
                data["razon_social_emisor"] = lines[i + 1].strip()
        if any(keyword in line.lower() for keyword in ['receptor', 'destinatario', 'cliente']):
            if i + 1 < len(lines):
                data["razon_social_receptor"] = lines[i + 1].strip()
    
    # Intentar extraer tabla de items (búsqueda básica)
    # Esto es una versión simplificada; puedes mejorarlo con pdfplumber o tabula-py
    items_section = ""
    for i, line in enumerate(lines):
        if any(keyword in line.lower() for keyword in ['descripción', 'item', 'producto', 'cantidad', 'precio']):
            # Capturar las siguientes 5-10 líneas como posibles items
            items_section = '\n'.join(lines[i:min(i+10, len(lines))])
            break
    data["items_detalle"] = items_section[:500]  # Limitar a 500 caracteres
    
    return data


@app.post("/upload_pdfs")
async def upload_pdfs(files: List[UploadFile] = File(...)):
    """
    Endpoint para procesar múltiples archivos PDF escaneados.
    Retorna un archivo Excel consolidado con toda la información extraída.
    """
    if not files:
        raise HTTPException(status_code=400, detail="No se proporcionaron archivos")
    
    all_extracted_data = []
    
    # Crear directorio temporal para archivos PDF
    with tempfile.TemporaryDirectory() as temp_dir:
        for file in files:
            if not file.filename.endswith('.pdf'):
                continue
            
            try:
                # Guardar archivo temporalmente
                temp_pdf_path = os.path.join(temp_dir, file.filename)
                with open(temp_pdf_path, "wb") as buffer:
                    content = await file.read()
                    buffer.write(content)
                
                # Extraer texto con OCR
                print(f"Procesando {file.filename}...")
                text = extract_text_from_pdf(temp_pdf_path)
                
                # Extraer datos estructurados
                extracted_data = extract_structured_data(text)
                extracted_data["nombre_archivo"] = file.filename
                extracted_data["texto_completo"] = text[:1000]  # Primeros 1000 caracteres para referencia
                
                all_extracted_data.append(extracted_data)
                
            except Exception as e:
                print(f"Error procesando {file.filename}: {str(e)}")
                import traceback
                traceback.print_exc()
                # Agregar registro con error
                all_extracted_data.append({
                    "nombre_archivo": file.filename,
                    "razon_social_emisor": "",
                    "razon_social_receptor": "",
                    "numero_documento": "",
                    "fecha_emision": "",
                    "fecha_vencimiento": "",
                    "monto_total": "",
                    "subtotal": "",
                    "items_detalle": "",
                    "texto_completo": f"ERROR: {str(e)}"
                })
    
    if not all_extracted_data:
        raise HTTPException(status_code=400, detail="No se pudieron procesar los archivos")
    
    # Crear DataFrame con Pandas
    df = pd.DataFrame(all_extracted_data)
    
    # Reordenar columnas
    column_order = [
        "nombre_archivo",
        "razon_social_emisor",
        "razon_social_receptor",
        "numero_documento",
        "fecha_emision",
        "fecha_vencimiento",
        "subtotal",
        "monto_total",
        "items_detalle",
        "texto_completo"
    ]
    df = df[column_order]
    
    # Generar archivo Excel en memoria
    excel_filename = f"documentos_procesados_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    
    try:
        # Crear el Excel en un buffer en memoria
        excel_buffer = io.BytesIO()
        with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='Documentos')
        
        # Obtener el contenido del buffer como bytes
        excel_buffer.seek(0)
        excel_content = excel_buffer.read()  # read() en lugar de getvalue()
        
        # Retornar el archivo directamente como Response con headers apropiados
        return Response(
            content=excel_content,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={
                "Content-Disposition": f'attachment; filename="{excel_filename}"',
                "Content-Length": str(len(excel_content))
            }
        )
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error al generar Excel: {str(e)}")


@app.get("/")
async def root():
    return {"message": "API de Procesamiento de PDFs Escaneados", "version": "1.0.0"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

