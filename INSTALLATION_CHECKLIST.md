# ✅ Checklist de Instalación y Verificación

## 📋 Pre-requisitos

### 1. Python
```bash
python --version
# Debe mostrar: Python 3.8 o superior
```
- [ ] Python 3.8+ instalado

### 2. pip
```bash
pip --version
# Debe mostrar versión de pip
```
- [ ] pip actualizado

### 3. FFmpeg
```bash
ffmpeg -version
# Debe mostrar versión de FFmpeg
```
- [ ] FFmpeg instalado

**Si no está instalado:**
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get update
sudo apt-get install ffmpeg

# Windows
# Descargar de: https://ffmpeg.org/download.html
# Agregar al PATH del sistema
```

---

## 📦 Instalación del Proyecto

### 1. Clonar/Descargar el Proyecto
```bash
cd /ruta/donde/esta/el/proyecto
```
- [ ] Proyecto descargado

### 2. Crear Entorno Virtual (Recomendado)
```bash
python -m venv venv
```
- [ ] Entorno virtual creado

### 3. Activar Entorno Virtual
```bash
# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```
- [ ] Entorno virtual activado
- [ ] Prompt muestra `(venv)`

### 4. Instalar Dependencias
```bash
pip install -r requirements.txt
```
- [ ] Todas las dependencias instaladas sin errores

### 5. Verificar Instalación de Dependencias
```bash
pip list
```
Debes ver:
- google-generativeai
- python-dotenv
- newspaper3k
- nltk
- openai
- pydub
- mutagen

- [ ] Todas las dependencias listadas

### 6. Configurar Variables de Entorno
```bash
# Crear archivo .env
touch .env

# Editar con tu editor favorito
nano .env
# o
code .env
```

Contenido del `.env`:
```
GEMINI_API_KEY="tu_clave_de_gemini_aqui"
OPENAI_API_KEY="tu_clave_de_openai_aqui"
```

- [ ] Archivo `.env` creado
- [ ] GEMINI_API_KEY configurada
- [ ] OPENAI_API_KEY configurada

---

## 🔑 Obtener API Keys

### Gemini API Key
1. Ve a: https://makersuite.google.com/app/apikey
2. Crea un proyecto (si no tienes)
3. Genera una nueva API key
4. Copia la key al `.env`

- [ ] Gemini API key obtenida y configurada

### OpenAI API Key
1. Ve a: https://platform.openai.com/api-keys
2. Crea una cuenta (si no tienes)
3. Ve a "API Keys"
4. Crea una nueva key
5. Copia la key al `.env`

**Importante:** Asegúrate de tener créditos en tu cuenta OpenAI

- [ ] OpenAI API key obtenida y configurada
- [ ] Cuenta tiene créditos disponibles

---

## ✅ Verificación de Instalación

### Test 1: Importar Módulos
```bash
python -c "import openai; import google.generativeai; import pydub; print('✓ Todos los módulos OK')"
```
- [ ] No hay errores de importación

### Test 2: Verificar FFmpeg en pydub
```bash
python -c "from pydub import AudioSegment; print('✓ pydub puede usar FFmpeg')"
```
- [ ] pydub detecta FFmpeg correctamente

### Test 3: Verificar Variables de Entorno
```bash
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('GEMINI:', 'OK' if os.getenv('GEMINI_API_KEY') else 'FALTA'); print('OPENAI:', 'OK' if os.getenv('OPENAI_API_KEY') else 'FALTA')"
```
- [ ] Ambas API keys se cargan correctamente

### Test 4: Verificar Estructura de Carpetas
```bash
ls -la
```
Debes ver:
- main.py
- main_podcast.py
- podcast_builder.py
- test_podcast.py
- articulos/ (carpeta)
- requirements.txt
- .env

- [ ] Todos los archivos principales presentes

---

## 🧪 Pruebas de Funcionalidad

### Prueba 1: Sistema Básico (main.py original)
```bash
python main.py
# Cuando pregunte URL, ingresa: https://rpp.pe
```

**Resultado esperado:**
- Descarga y clasifica noticias
- Guarda archivos JSON en `articulos/`
- Genera archivos MP3 en `audio/`

- [ ] main.py funciona correctamente
- [ ] Artículos guardados en `articulos/`
- [ ] Audios generados en `audio/`

### Prueba 2: Sistema de Podcast (test_podcast.py)
```bash
python test_podcast.py
# Selecciona opción 1 (Prueba rápida)
```

**Resultado esperado:**
- Muestra artículos disponibles
- Genera podcast con 2-3 noticias
- Guarda episodio en `podcasts/`
- Limpia archivos temporales

- [ ] test_podcast.py ejecuta sin errores
- [ ] Episodio generado en `podcasts/`
- [ ] Audio se reproduce correctamente
- [ ] Calidad de audio es buena

### Prueba 3: Pipeline Completo (main_podcast.py)
```bash
python main_podcast.py
# Ingresa URL: https://rpp.pe
# Cantidad de noticias: 3
```

**Resultado esperado:**
- Clasificación exitosa
- Procesamiento de artículos
- Generación de podcast completo
- Episodio con metadatos

- [ ] main_podcast.py completa todo el pipeline
- [ ] Podcast profesional generado
- [ ] Metadatos presentes en el archivo
- [ ] Duración aproximada correcta

---

## 🎧 Verificación de Calidad de Audio

### Reproducir el Podcast Generado
```bash
# macOS
open podcasts/podcast_episodio_*.mp3

# Linux
xdg-open podcasts/podcast_episodio_*.mp3

# Windows
start podcasts/podcast_episodio_*.mp3
```

**Checklist de calidad:**
- [ ] Audio se reproduce sin problemas
- [ ] Voces suenan claras y naturales
- [ ] Intro y outro presentes
- [ ] Transiciones entre noticias
- [ ] Volumen consistente
- [ ] Sin ruido o distorsión
- [ ] Pausas naturales entre segmentos

### Verificar Metadatos
```bash
# Instalar si no tienes:
# pip install eyeD3

eyeD3 podcasts/podcast_episodio_*.mp3
```

**Debe mostrar:**
- Título del episodio
- Artista
- Álbum
- Fecha
- Género

- [ ] Metadatos correctos

---

## 🔍 Troubleshooting

### Problema: "ModuleNotFoundError"
**Solución:**
```bash
# Asegúrate de estar en el entorno virtual
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Reinstala dependencias
pip install -r requirements.txt
```

### Problema: "FFmpeg not found"
**Solución:**
```bash
# Verifica instalación
which ffmpeg  # macOS/Linux
where ffmpeg  # Windows

# Si no está, instala:
brew install ffmpeg  # macOS
```

### Problema: "Invalid API Key"
**Solución:**
```bash
# Verifica que las keys estén bien copiadas
cat .env

# No debe haber espacios ni comillas adicionales
# Correcto:   GEMINI_API_KEY="abc123..."
# Incorrecto: GEMINI_API_KEY = " abc123... "
```

### Problema: "Rate limit exceeded"
**Solución:**
- Espera 1-2 minutos
- Verifica tus límites en OpenAI dashboard
- Si es Gemini, verifica en Google Cloud Console

### Problema: "No se encontraron noticias"
**Solución:**
- Verifica que la URL del portal sea válida
- Intenta con otro portal (rpp.pe, elcomercio.pe)
- Revisa tu conexión a internet

### Problema: Audio con mala calidad
**Solución:**
```python
# En podcast_builder.py, línea ~350
final_audio.export(
    output_path,
    format="mp3",
    bitrate="256k",  # Aumentar de 192k a 256k
    parameters=["-ar", "48000"]  # Aumentar de 44100 a 48000
)
```

---

## 📊 Checklist Final

### Instalación Completa
- [ ] Python 3.8+ instalado
- [ ] FFmpeg instalado
- [ ] Entorno virtual creado y activado
- [ ] Dependencias instaladas
- [ ] Archivo .env configurado
- [ ] API keys válidas

### Funcionalidad Básica
- [ ] main.py funciona
- [ ] Artículos se descargan
- [ ] Audios se generan

### Funcionalidad de Podcast
- [ ] test_podcast.py funciona
- [ ] Podcast se genera correctamente
- [ ] Audio tiene buena calidad
- [ ] Metadatos presentes

### Pipeline Completo
- [ ] main_podcast.py ejecuta sin errores
- [ ] Clasificación funciona
- [ ] Procesamiento completo
- [ ] Podcast profesional generado

### Documentación
- [ ] README.md leído
- [ ] PODCAST_README.md consultado
- [ ] PODCAST_WORKFLOW.md revisado
- [ ] Ejemplos entendidos

---

## 🎯 Estado del Sistema

Una vez completado todo el checklist, tu sistema debe estar:

✅ **LISTO PARA USAR**

Puedes:
1. Generar podcasts de noticias automáticamente
2. Personalizar voces y estructura
3. Escalar a producción diaria
4. Distribuir como podcast real

---

## 🚀 Próximos Pasos

1. **Prueba con diferentes portales** de noticias
2. **Experimenta con diferentes voces** para encontrar tu estilo
3. **Ajusta la cantidad de noticias** según tu preferencia
4. **Considera automatizar** con scheduler (ver ADVANCED_EXAMPLES.md)
5. **Crea un feed RSS** para distribución (ver ejemplos)

---

## 📞 Necesitas Ayuda?

Si algo no funciona después de seguir este checklist:

1. **Revisa los logs** en consola para errores específicos
2. **Consulta PODCAST_README.md** sección "Solución de Problemas"
3. **Verifica las versiones** de las dependencias
4. **Prueba con menos noticias** primero (1-2) para aislar problemas

---

## ✨ ¡Felicidades!

Si llegaste hasta aquí y todo funciona:

🎉 **¡Tu sistema de podcast automatizado está listo!** 🎉

Ahora puedes:
- 📰 Convertir noticias en podcasts profesionales
- 🎙️ Personalizar voces y estructura
- 🤖 Automatizar la generación diaria
- 📡 Distribuir como podcast real

**¡Disfruta tu nuevo superpoder de generación de podcasts!** 🚀
