# News to Speech Pipeline 🎙️

> Transform news articles into professional podcast episodes automatically!

This README is available in English and Spanish.

---

## 🌟 English

### Description
A Python project that fetches news articles from a given source, classifies them using the Gemini API, extracts their content, and converts them to professional podcast episodes using OpenAI's Text-to-Speech API.

**✨ NEW: Professional Podcast Builder** - Create complete podcast episodes with multiple voices, intro/outro, natural transitions, background music, and audio post-processing!

### 🎯 Features
- 🔍 Automatic news classification with AI
- 📰 Smart content extraction and summarization
- 🎙️ **Professional podcast generation with multiple voices**
- 🎵 **Background music support (custom or auto-generated)**
- 🎬 **Intro/outro with customizable structure**
- 🔄 **Natural transitions between news segments**
- 🎛️ **Audio post-processing (normalization, compression)**
- 🏷️ **Complete ID3 metadata with artwork support**
- 💾 Individual audio files OR complete podcast episodes

### Project Structure
```
texto_voz/
├── main.py                  # Original pipeline (individual audios)
├── main_podcast.py          # 🆕 Enhanced pipeline (podcast episodes)
├── podcast_builder.py       # 🆕 Professional podcast builder
├── test_podcast.py          # 🆕 Testing and demo script
├── import_news.py           # Fetches article URLs
├── classify_news.py         # Classifies with Gemini API
├── news.py                  # Downloads and summarizes articles
├── text_to_speach.py        # Converts text to speech
├── articulos/               # Extracted articles (JSON)
├── audio/                   # Individual audio files
├── podcasts/                # 🆕 Complete podcast episodes
├── PODCAST_README.md        # 🆕 Complete podcast documentation
├── PODCAST_WORKFLOW.md      # 🆕 Visual workflow diagram
├── MUSICA_FONDO.md          # 🆕 Background music guide
├── assets/music/            # 🆕 Background music folder
└── requirements.txt         # Project dependencies
```

### Installation
1.  Clone the repository.
2.  Create a virtual environment (recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Install FFmpeg (required for podcast generation):
    ```bash
    # macOS
    brew install ffmpeg
    
    # Ubuntu/Debian
    sudo apt-get install ffmpeg
    
    # Windows: Download from https://ffmpeg.org/download.html
    ```
5. Create a `.env` file in the root of the project and add your API keys:
    ```
    GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
    OPENAI_API_KEY="YOUR_OPENAI_API_KEY"
    ```

### Usage

#### 🎙️ Option 1: Generate Professional Podcast (Recommended)
```bash
python main_podcast.py
```
This will create a complete podcast episode with:
- Professional intro and outro
- Multiple voices (host + narrator)
- Natural transitions
- **Optional background music** 🎵
- Audio post-processing
- Complete metadata

**New!** You'll be asked if you want to add background music. Place your music files in `assets/music/` or the system will generate ambient tones automatically.

**Output**: `podcasts/podcast_episodio_YYYY-MM-DD.mp3`

#### 📻 Option 2: Generate Individual Audio Files
```bash
python main.py
```
This creates separate audio files for each article (original behavior).

**Output**: `audio/article_name.mp3` (one per article)

#### 🧪 Option 3: Test with Existing Articles
```bash
python test_podcast.py
```
Interactive testing menu to try different configurations without downloading new articles.

### 🎭 Podcast Features

**Multiple Voices:**
- `onyx` (masculine, deep) - Host/Presenter
- `nova` (feminine, clear) - News Narrator
- `alloy` (neutral) - Alternative reporter

**Episode Structure:**
1. 🎵 Intro with welcome message
2. 📰 News segments (intro → body → conclusion)
3. 🔄 Natural transitions
4. 🎵 Outro with summary and goodbye

**Audio Quality:**
- Format: MP3 @ 192 kbps
- Sample rate: 44.1 kHz
- Volume normalization
- Dynamic range compression

### 📖 Documentation
- **PODCAST_README.md** - Complete podcast system guide
- **PODCAST_WORKFLOW.md** - Visual workflow and examples
- **MUSICA_FONDO.md** - Background music setup and usage 🆕
- **GEMINI.md** - Gemini API configuration

### 💰 Estimated Costs (per episode)
- OpenAI TTS: ~$0.05
- Gemini API: ~$0.02-0.05
- **Total: ~$0.07-0.10 per episode**

---

## 🌟 Español

### Descripción
Un proyecto en Python que obtiene artículos de noticias desde una fuente, los clasifica usando la API de Gemini, extrae su contenido y los convierte en episodios de podcast profesionales usando la API de Text-to-Speech de OpenAI.

**✨ NUEVO: Constructor de Podcast Profesional** - ¡Crea episodios completos con múltiples voces, intro/outro, transiciones naturales, música de fondo y postprocesamiento de audio!

### 🎯 Características
- 🔍 Clasificación automática de noticias con IA
- 📰 Extracción y resumen inteligente de contenido
- 🎙️ **Generación de podcast profesional con múltiples voces**
- 🎵 **Música de fondo personalizable (propia o auto-generada)**
- 🎬 **Intro/outro con estructura personalizable**
- 🔄 **Transiciones naturales entre segmentos de noticias**
- 🎛️ **Postprocesamiento de audio (normalización, compresión)**
- 🏷️ **Metadatos ID3 completos con soporte de portada**
- 💾 Archivos de audio individuales O episodios completos de podcast

### Estructura del Proyecto
```
texto_voz/
├── main.py                  # Pipeline original (audios individuales)
├── main_podcast.py          # 🆕 Pipeline mejorado (episodios de podcast)
├── podcast_builder.py       # 🆕 Constructor profesional de podcast
├── test_podcast.py          # 🆕 Script de pruebas y demo
├── import_news.py           # Obtiene URLs de artículos
├── classify_news.py         # Clasifica con API de Gemini
├── news.py                  # Descarga y resume artículos
├── text_to_speach.py        # Convierte texto a voz
├── articulos/               # Artículos extraídos (JSON)
├── audio/                   # Archivos de audio individuales
├── podcasts/                # 🆕 Episodios completos de podcast
├── PODCAST_README.md        # 🆕 Documentación completa del podcast
├── PODCAST_WORKFLOW.md      # 🆕 Diagrama visual del flujo
├── MUSICA_FONDO.md          # 🆕 Guía de música de fondo
├── assets/music/            # 🆕 Carpeta de música de fondo
└── requirements.txt         # Dependencias del proyecto
```

### Instalación
1.  Clona el repositorio.
2.  Crea un entorno virtual (recomendado):
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    ```
3.  Instala las dependencias:
    ```bash
    pip install -r requirements.txt
    ```
4.  Instala FFmpeg (requerido para generación de podcast):
    ```bash
    # macOS
    brew install ffmpeg
    
    # Ubuntu/Debian
    sudo apt-get install ffmpeg
    
    # Windows: Descargar de https://ffmpeg.org/download.html
    ```
5. Crea un archivo `.env` en la raíz del proyecto y añade tus claves de API:
    ```
    GEMINI_API_KEY="TU_CLAVE_DE_API_DE_GEMINI"
    OPENAI_API_KEY="TU_CLAVE_DE_API_DE_OPENAI"
    ```

### Uso

#### 🎙️ Opción 1: Generar Podcast Profesional (Recomendado)
```bash
python main_podcast.py
```
Esto creará un episodio completo de podcast con:
- Intro y outro profesionales
- Múltiples voces (presentador + narrador)
- Transiciones naturales
- **Música de fondo opcional** 🎵
- Postprocesamiento de audio
- Metadatos completos

**¡Nuevo!** Se te preguntará si deseas añadir música de fondo. Coloca tus archivos de música en `assets/music/` o el sistema generará tonos ambientales automáticamente.

**Salida**: `podcasts/podcast_episodio_YYYY-MM-DD.mp3`

#### 📻 Opción 2: Generar Archivos de Audio Individuales
```bash
python main.py
```
Esto crea archivos de audio separados para cada artículo (comportamiento original).

**Salida**: `audio/nombre_articulo.mp3` (uno por artículo)

#### 🧪 Opción 3: Probar con Artículos Existentes
```bash
python test_podcast.py
```
Menú interactivo de pruebas para probar diferentes configuraciones sin descargar nuevas noticias.

### 🎭 Características del Podcast

**Múltiples Voces:**
- `onyx` (masculina, profunda) - Presentador
- `nova` (femenina, clara) - Narradora de Noticias
- `alloy` (neutral) - Reportero Alternativo

**Estructura del Episodio:**
1. 🎵 Intro con mensaje de bienvenida
2. 📰 Segmentos de noticias (intro → cuerpo → conclusión)
3. 🔄 Transiciones naturales
4. 🎵 Outro con resumen y despedida

**Calidad de Audio:**
- Formato: MP3 @ 192 kbps
- Frecuencia de muestreo: 44.1 kHz
- Normalización de volumen
- Compresión de rango dinámico

### 📖 Documentación
- **PODCAST_README.md** - Guía completa del sistema de podcast
- **PODCAST_WORKFLOW.md** - Flujo de trabajo visual y ejemplos
- **MUSICA_FONDO.md** - Configuración y uso de música de fondo 🆕
- **GEMINI.md** - Configuración de API de Gemini

### 💰 Costos Estimados (por episodio)
- OpenAI TTS: ~$0.05
- Gemini API: ~$0.02-0.05
- **Total: ~$0.07-0.10 por episodio**

### 🚀 Inicio Rápido

```bash
# 1. Clonar e instalar
git clone <tu-repositorio>
cd texto_voz
pip install -r requirements.txt

# 2. Configurar API keys
echo 'GEMINI_API_KEY="tu_key"' > .env
echo 'OPENAI_API_KEY="tu_key"' >> .env

# 3. Instalar FFmpeg
brew install ffmpeg  # macOS

# 4. Generar tu primer podcast
python main_podcast.py
```

### 📞 Soporte

¿Problemas? Revisa:
1. ✅ FFmpeg instalado correctamente
2. ✅ API keys válidas en `.env`
3. ✅ Dependencias instaladas
4. ✅ `PODCAST_README.md` para guía detallada

---

## 📝 License

MIT License - Feel free to use and modify!

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## ⭐ Acknowledgments

- OpenAI for TTS API
- Google Gemini for AI classification
- newspaper3k for article extraction
- pydub for audio processing
