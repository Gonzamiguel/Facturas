import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function App() {
  const [files, setFiles] = useState([]);
  const [isProcessing, setIsProcessing] = useState(false);
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    const selectedFiles = Array.from(e.target.files);
    const pdfFiles = selectedFiles.filter(file => file.type === 'application/pdf' || file.name.endsWith('.pdf'));
    
    if (pdfFiles.length !== selectedFiles.length) {
      setError('Algunos archivos no son PDFs y fueron omitidos.');
    } else {
      setError('');
    }
    
    setFiles(pdfFiles);
    setMessage('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (files.length === 0) {
      setError('Por favor, selecciona al menos un archivo PDF.');
      return;
    }

    setIsProcessing(true);
    setError('');
    setMessage('Procesando archivos... Esto puede tomar varios minutos.');

    try {
      const formData = new FormData();
      files.forEach(file => {
        formData.append('files', file);
      });

      const response = await axios.post(`${API_URL}/upload_pdfs`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
        responseType: 'blob',
      });

      // Verificar que recibimos datos
      if (!response.data) {
        throw new Error('No se recibieron datos del servidor');
      }

      // Asegurar que tenemos un Blob con el tipo MIME correcto
      let blob;
      if (response.data instanceof Blob) {
        blob = response.data;
        // Asegurar el tipo MIME correcto
        if (blob.type !== 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet') {
          blob = new Blob([blob], {
            type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
          });
        }
      } else {
        blob = new Blob([response.data], {
          type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        });
      }

      // Crear URL para descargar el archivo
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      
      // Obtener el nombre del archivo del header Content-Disposition
      const contentDisposition = response.headers['content-disposition'];
      let filename = 'documentos_procesados.xlsx';
      if (contentDisposition) {
        // Intentar diferentes formatos de Content-Disposition
        const filenameMatch = contentDisposition.match(/filename[^;=\n]*=((['"]).*?\2|[^;\n]*)/i);
        if (filenameMatch && filenameMatch[1]) {
          filename = filenameMatch[1].replace(/['"]/g, '').trim();
        } else {
          // Formato alternativo
          const altMatch = contentDisposition.match(/filename="?([^"]+)"?/i);
          if (altMatch && altMatch[1]) {
            filename = altMatch[1].trim();
          }
        }
      }
      
      // Asegurar que el nombre tenga la extensión correcta
      if (!filename.endsWith('.xlsx')) {
        filename = filename + '.xlsx';
      }
      
      link.setAttribute('download', filename);
      link.style.display = 'none';
      document.body.appendChild(link);
      link.click();
      
      // Limpiar después de un breve delay
      setTimeout(() => {
        if (document.body.contains(link)) {
          document.body.removeChild(link);
        }
        window.URL.revokeObjectURL(url);
      }, 200);

      setMessage(`¡Éxito! Se procesaron ${files.length} archivo(s) y se generó el Excel.`);
      setFiles([]);
      
      // Limpiar el input de archivos
      const fileInput = document.querySelector('input[type="file"]');
      if (fileInput) {
        fileInput.value = '';
      }
    } catch (err) {
      console.error('Error:', err);
      
      let errorMessage = 'Error al procesar los archivos.';
      
      if (err.response) {
        // Error del servidor
        errorMessage = err.response.data?.detail || err.response.data?.message || errorMessage;
      } else if (err.request) {
        // No se recibió respuesta del servidor
        errorMessage = 'No se pudo conectar con el servidor. Asegúrate de que el backend esté corriendo en http://localhost:8000';
      } else {
        // Error al configurar la petición
        errorMessage = `Error: ${err.message}`;
      }
      
      setError(errorMessage);
      setMessage('');
    } finally {
      setIsProcessing(false);
    }
  };

  const handleRemoveFile = (index) => {
    const newFiles = files.filter((_, i) => i !== index);
    setFiles(newFiles);
  };

  return (
    <div className="App">
      <div className="container">
        <header className="header">
          <h1>📄 Procesador de PDFs Escaneados</h1>
          <p className="subtitle">
            Carga múltiples archivos PDF escaneados y obtén un Excel consolidado con la información extraída
          </p>
        </header>

        <form onSubmit={handleSubmit} className="upload-form">
          <div className="file-input-wrapper">
            <label htmlFor="pdf-files" className="file-label">
              <span className="file-label-text">
                {files.length > 0 
                  ? `${files.length} archivo(s) seleccionado(s)` 
                  : 'Selecciona archivos PDF'}
              </span>
              <input
                id="pdf-files"
                type="file"
                multiple
                accept=".pdf,application/pdf"
                onChange={handleFileChange}
                disabled={isProcessing}
                className="file-input"
              />
            </label>
          </div>

          {files.length > 0 && (
            <div className="files-list">
              <h3>Archivos seleccionados:</h3>
              <ul>
                {files.map((file, index) => (
                  <li key={index} className="file-item">
                    <span className="file-name">{file.name}</span>
                    <span className="file-size">
                      ({(file.size / 1024 / 1024).toFixed(2)} MB)
                    </span>
                    {!isProcessing && (
                      <button
                        type="button"
                        onClick={() => handleRemoveFile(index)}
                        className="remove-btn"
                      >
                        ✕
                      </button>
                    )}
                  </li>
                ))}
              </ul>
            </div>
          )}

          <button
            type="submit"
            disabled={files.length === 0 || isProcessing}
            className="submit-btn"
          >
            {isProcessing ? 'Procesando...' : 'Procesar y Descargar Excel'}
          </button>

          {message && <div className="message success">{message}</div>}
          {error && <div className="message error">{error}</div>}
        </form>

        <div className="info-section">
          <h3>ℹ️ Información</h3>
          <ul>
            <li>La aplicación procesa documentos escaneados usando OCR</li>
            <li>Extrae información como: emisor, receptor, fechas, números de documento y montos</li>
            <li>El procesamiento puede tardar varios minutos dependiendo del número y tamaño de los archivos</li>
            <li>Asegúrate de que los PDFs sean escaneados (imágenes), no PDFs de texto</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default App;

