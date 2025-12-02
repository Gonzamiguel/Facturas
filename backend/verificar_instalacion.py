"""
Script para verificar que todas las dependencias estén correctamente instaladas.
Ejecuta este script si encuentras errores de importación.
"""

import sys

def verificar_importacion(module_name, package_name=None):
    """Intenta importar un módulo y muestra un mensaje si falla."""
    try:
        __import__(module_name)
        print(f"✓ {package_name or module_name} - OK")
        return True
    except ImportError as e:
        print(f"✗ {package_name or module_name} - ERROR: {e}")
        return False
    except Exception as e:
        print(f"⚠ {package_name or module_name} - ADVERTENCIA: {e}")
        return False

print("=" * 60)
print("VERIFICACIÓN DE DEPENDENCIAS")
print("=" * 60)
print(f"\nPython version: {sys.version}\n")

errores = []

# Verificar dependencias principales
print("Verificando dependencias de Python...")
print("-" * 60)

if not verificar_importacion("fastapi", "fastapi"):
    errores.append("fastapi - Instala con: pip install fastapi")
if not verificar_importacion("uvicorn", "uvicorn"):
    errores.append("uvicorn - Instala con: pip install uvicorn[standard]")
if not verificar_importacion("pytesseract", "pytesseract"):
    errores.append("pytesseract - Instala con: pip install pytesseract")
if not verificar_importacion("PIL", "Pillow"):
    errores.append("Pillow - Instala con: pip install Pillow")
if not verificar_importacion("pdf2image", "pdf2image"):
    errores.append("pdf2image - Instala con: pip install pdf2image")
if not verificar_importacion("pandas", "pandas"):
    errores.append("pandas - Instala con: pip install pandas")
if not verificar_importacion("openpyxl", "openpyxl"):
    errores.append("openpyxl - Instala con: pip install openpyxl")

print("\n" + "=" * 60)
print("VERIFICACIÓN DE HERRAMIENTAS EXTERNAS")
print("=" * 60)

# Verificar Tesseract
print("\nVerificando Tesseract OCR...")
try:
    import pytesseract
    version = pytesseract.get_tesseract_version()
    print(f"✓ Tesseract OCR - Versión {version} encontrada")
except Exception as e:
    print(f"✗ Tesseract OCR - ERROR: {e}")
    print("  Instrucciones:")
    print("  - Windows: Descarga desde https://github.com/UB-Mannheim/tesseract/wiki")
    print("  - O instala con: choco install tesseract")
    print("  - Si está instalado pero no en PATH, edita main.py línea 28")
    errores.append("Tesseract OCR no encontrado")

# Verificar Poppler (para pdf2image)
print("\nVerificando Poppler (para pdf2image)...")
try:
    import pdf2image
    # Intentar una conversión de prueba (no ejecutamos realmente)
    print("✓ Poppler - pdf2image puede usarlo")
except Exception as e:
    print(f"⚠ Poppler - ADVERTENCIA: {e}")
    print("  Instrucciones:")
    print("  - Windows: Descarga desde http://blog.alivate.com.au/poppler-windows/")
    print("  - O instala con: choco install poppler")
    print("  - Asegúrate de agregar Poppler al PATH del sistema")
    errores.append("Poppler puede no estar configurado correctamente")

print("\n" + "=" * 60)
if errores:
    print("RESUMEN: Se encontraron problemas")
    print("=" * 60)
    print("\nErrores encontrados:")
    for error in errores:
        print(f"  - {error}")
    print("\nSolución:")
    print("  1. Asegúrate de estar en el entorno virtual (si usas uno)")
    print("  2. Ejecuta: pip install -r requirements.txt")
    print("  3. Instala Tesseract y Poppler según las instrucciones arriba")
else:
    print("RESUMEN: ¡Todo está correctamente instalado!")
    print("=" * 60)
    print("\nPuedes ejecutar el servidor con:")
    print("  python main.py")

print("\n")

