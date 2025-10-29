# 🎙️ Sistema de Generación de Podcasts de Noticias

## 📋 Descripción

Este módulo transforma tu proyecto de texto-a-voz en un generador profesional de podcasts de noticias con:

- ✅ Múltiples voces (presentador, narrador)
- ✅ Introducción y cierre profesionales
- ✅ Guiones mejorados con IA
- ✅ Pausas y transiciones naturales
- ✅ Postprocesamiento de audio (normalización, compresión)
- ✅ Metadatos ID3 completos
- ✅ Estructura de episodio real

---

## 🛠️ Instalación

### 1. Instalar dependencias adicionales

```bash
pip install -r requirements.txt
```

### 2. Instalar FFmpeg (requerido por pydub)

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt-get install ffmpeg
```

**Windows:**
- Descargar de https://ffmpeg.org/download.html
- Agregar al PATH

---

## 🚀 Uso

### Opción 1: Script principal con podcast

```bash
python main_podcast.py
```

El script te guiará paso a paso:
1. Ingresar URL del portal de noticias
2. Seleccionar cantidad de noticias
3. El sistema genera automáticamente el podcast

### Opción 2: Usar como módulo

```python
from podcast_builder import create_podcast_from_articles

# Desde tus artículos JSON
article_paths = [
    'articulos/noticia1.json',
    'articulos/noticia2.json',
    'articulos/noticia3.json'
]

podcast_path = create_podcast_from_articles(
    article_paths, 
    output_folder="podcasts"
)

print(f"Podcast generado: {podcast_path}")
```

### Opción 3: Control completo con la clase

```python
from podcast_builder import PodcastEpisode
import json

# Cargar noticias
noticias = []
for path in article_paths:
    with open(path, 'r') as f:
        noticias.append(json.load(f))

# Crear episodio
episode = PodcastEpisode(
    noticias_data=noticias,
    fecha="2025-10-29",
    output_folder="podcasts"
)

# Personalizar voces
episode.voices = {
    "host": "onyx",      # Voz masculina profunda
    "narrator": "nova",   # Voz femenina clara
    "reporter": "shimmer" # Voz femenina suave
}

# Construir episodio
podcast_path = episode.build_episode(
    add_metadata=True,
    cover_image="assets/portada.jpg"  # Opcional
)
```

---

## 🎭 Voces Disponibles

El sistema usa las voces de OpenAI TTS:

| Voz | Descripción | Uso recomendado |
|-----|-------------|------------------|
| `alloy` | Neutral | Reportes generales |
| `echo` | Masculina | Presentador |
| `fable` | Neutra cálida | Narración |
| `onyx` | Masculina profunda | **Host principal** |
| `nova` | Femenina clara | **Narrador noticias** |
| `shimmer` | Femenina suave | Entrevistas |

---

## 📁 Estructura de Salida

```
proyecto_voz/
├── podcasts/
│   ├── podcast_episodio_2025-10-29.mp3  ← Episodio final
│   └── temp/                              ← Archivos temporales (se eliminan)
├── articulos/                             ← JSONs de noticias
└── audio/                                 ← Audios individuales (obsoletos)
```

---

## 🎨 Características del Episodio Generado

### Estructura:
1. **Intro** (voz host):
   - Saludo
   - Fecha
   - Preview de noticias

2. **Noticias** (voz narrator):
   - Intro enganchadora
   - Cuerpo con IA mejorada
   - Cierre/transición
   - Pausas naturales entre secciones

3. **Outro** (voz host):
   - Resumen
   - Despedida

### Postprocesamiento:
- ✅ Normalización de volumen
- ✅ Compresión dinámica
- ✅ Exportación a 192 kbps
- ✅ Sample rate 44.1 kHz

### Metadatos ID3:
- Título: "Noticias del Día - YYYY-MM-DD"
- Artista: "Podcast de Noticias"
- Álbum: "Noticias del Día"
- Género: "News & Politics"
- Portada (opcional)

---

## 🔧 Configuración Avanzada

### Cambiar velocidad de voz

```python
# En podcast_builder.py, línea ~111
with openai_client.audio.speech.with_streaming_response.create(
    model="gpt-4o-mini-tts",
    voice=voice,
    input=text,
    speed=1.1  # 0.25 a 4.0 (1.0 = normal)
) as response:
```

### Ajustar duración de pausas

```python
# Pausas en milisegundos
segments.append(AudioSegment.silent(duration=800))  # 0.8 segundos
```

### Personalizar prompt de guion

Edita el prompt en `generate_script_with_ai()` (línea ~68) para cambiar el estilo:
- Más formal/informal
- Más corto/largo
- Diferente estructura

---

## 📊 Ejemplo de Flujo Completo

```python
from classify_news import run_classification
from news import process_article
from podcast_builder import create_podcast_from_articles

# 1. Obtener y clasificar noticias
portal = "https://rpp.pe"
noticias = run_classification(portal, analysis_limit=100, top_n=3)

# 2. Procesar artículos
article_paths = process_article(noticias)

# 3. Generar podcast
podcast = create_podcast_from_articles(article_paths)

print(f"✅ Podcast listo: {podcast}")
```

---

## 🐛 Solución de Problemas

### Error: "FFmpeg not found"
```bash
# Instalar FFmpeg según tu sistema operativo
brew install ffmpeg  # macOS
```

### Error: "Rate limit exceeded"
- Espera unos segundos entre ejecuciones
- Verifica tus créditos de OpenAI

### Audio con mucho eco/ruido
```python
# Ajustar compresión dinámica
final_audio = compress_dynamic_range(
    final_audio,
    threshold=-20.0,  # Más negativo = menos compresión
    ratio=4.0,        # Más bajo = más suave
    attack=5.0,
    release=50.0
)
```

### Episodio muy largo
- Reduce `top_n` en la clasificación
- Edita los resúmenes generados por Gemini para ser más concisos

---

## 🎯 Próximas Mejoras Sugeridas

1. **Música de fondo**: Agregar intro/outro musical
2. **Jingles**: Transiciones sonoras entre noticias
3. **Feed RSS**: Publicar automáticamente como podcast
4. **Múltiples idiomas**: Traducción automática
5. **Capítulos**: Timestamps para cada noticia
6. **Portada dinámica**: Generar con IA
7. **Transcripción**: Incluir texto del episodio

---

## 📝 Notas

- Cada episodio genera aproximadamente 1-2 min por noticia
- Los archivos temporales se eliminan automáticamente
- Los metadatos se agregan solo si se especifica
- El sistema requiere conexión a internet (APIs)

---

## 💡 Consejos

1. **Prueba con pocas noticias primero** (top_n=2) para verificar calidad
2. **Revisa los guiones generados** por la IA antes de producción
3. **Usa resúmenes** en lugar de texto completo para episodios más cortos
4. **Experimenta con diferentes voces** para encontrar tu estilo
5. **Agrega música** para un toque más profesional

---

## 🤝 Integración con tu Pipeline Actual

El nuevo sistema es **compatible** con tu código actual:

- ✅ `main.py` sigue funcionando igual
- ✅ `text_to_speach.py` se mantiene para audios individuales
- ✅ `main_podcast.py` es una alternativa mejorada
- ✅ Puedes usar ambos sistemas en paralelo

---

## 📞 Soporte

Si tienes problemas:
1. Verifica que FFmpeg esté instalado
2. Confirma que tus API keys sean válidas
3. Revisa los logs en consola para errores específicos
