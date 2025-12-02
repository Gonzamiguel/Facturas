# Instrucciones para Instalar el Idioma Español en Tesseract

## Método 1: PowerShell como Administrador (Recomendado)

### Paso 1: Abrir PowerShell como Administrador

1. Presiona la tecla **Windows** en tu teclado
2. Escribe: **PowerShell**
3. Verás "Windows PowerShell" en los resultados
4. **Clic derecho** sobre "Windows PowerShell"
5. Selecciona **"Ejecutar como administrador"**
6. Confirma el mensaje de Control de Cuentas de Usuario (UAC)

### Paso 2: Navegar a tu proyecto

En la ventana de PowerShell que se abrió, escribe:

```powershell
cd "C:\Users\Gonzalo Miguel\Desktop\PyContable"
```

Presiona Enter.

### Paso 3: Ejecutar el script

Ahora ejecuta:

```powershell
.\instalar_idioma_espanol_tesseract.ps1
```

Presiona Enter. El script descargará e instalará automáticamente el idioma español.

---

## Método 2: Instalación Manual

Si prefieres hacerlo manualmente:

### Paso 1: Descargar el archivo

1. Abre tu navegador
2. Ve a: https://github.com/tesseract-ocr/tessdata/raw/main/spa.traineddata
3. El archivo se descargará automáticamente (o haz clic derecho → "Guardar como")

### Paso 2: Copiar el archivo

1. Abre el Explorador de Archivos de Windows
2. Navega a: `C:\Program Files\Tesseract-OCR\tessdata\`
3. Copia el archivo `spa.traineddata` que descargaste a esta carpeta

**Nota**: Puede que necesites permisos de administrador para copiar archivos a `C:\Program Files\`

---

## Verificar la Instalación

Después de instalar, verifica que el archivo esté en su lugar:

```powershell
Test-Path "C:\Program Files\Tesseract-OCR\tessdata\spa.traineddata"
```

Debería mostrar: `True`

---

## Reiniciar el Servidor

Después de instalar el idioma español:

1. Detén el servidor backend (Ctrl+C en la terminal donde está corriendo)
2. Reinícialo:
   ```powershell
   cd backend
   python main.py
   ```

Ahora el OCR funcionará con español y será más preciso para documentos en español.

