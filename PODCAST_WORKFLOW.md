# 🎙️ FLUJO DEL PODCAST BUILDER

## 📊 Diagrama del Pipeline Completo

```
┌─────────────────────────────────────────────────────────────────┐
│                    ENTRADA: URL Portal                          │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│  FASE 1: CLASIFICACIÓN (classify_news.py)                       │
│  ┌────────────────────────────────────────────────────┐         │
│  │ 1. Obtener URLs del portal                         │         │
│  │ 2. Enviar a Gemini para clasificar                 │         │
│  │ 3. Seleccionar top N más relevantes                │         │
│  └────────────────────────────────────────────────────┘         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│  FASE 2: EXTRACCIÓN (news.py)                                   │
│  ┌────────────────────────────────────────────────────┐         │
│  │ 1. Descargar contenido de cada noticia             │         │
│  │ 2. Parsear con newspaper3k                         │         │
│  │ 3. Generar resumen con Gemini                      │         │
│  │ 4. Guardar JSON por noticia                        │         │
│  └────────────────────────────────────────────────────┘         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│  FASE 3: CONSTRUCCIÓN PODCAST (podcast_builder.py) 🆕           │
│                                                                  │
│  ┌────────────────────────────────────────────────────┐         │
│  │ 🎤 PASO 1: GENERAR INTRO                           │         │
│  │    ├─ Crear texto de bienvenida                    │         │
│  │    ├─ Convertir a audio (voz: onyx)                │         │
│  │    └─ [Opcional] Añadir música de fondo            │         │
│  └────────────────────────────────────────────────────┘         │
│                            │                                     │
│                            ▼                                     │
│  ┌────────────────────────────────────────────────────┐         │
│  │ 📰 PASO 2: PROCESAR CADA NOTICIA                   │         │
│  │                                                     │         │
│  │  Para cada noticia en el episodio:                 │         │
│  │                                                     │         │
│  │  2.1 Mejorar guion con Gemini                      │         │
│  │      ├─ Intro enganchadora                         │         │
│  │      ├─ Cuerpo conversacional                      │         │
│  │      └─ Cierre/transición                          │         │
│  │                                                     │         │
│  │  2.2 Generar audios separados                      │         │
│  │      ├─ Intro → TTS (voz: nova)                    │         │
│  │      ├─ Pausa 0.5s                                 │         │
│  │      ├─ Cuerpo → TTS (voz: nova)                   │         │
│  │      ├─ Pausa 0.5s                                 │         │
│  │      └─ Cierre → TTS (voz: nova)                   │         │
│  │                                                     │         │
│  │  2.3 Agregar transición                            │         │
│  │      └─ "Continuamos" → TTS (voz: onyx)            │         │
│  └────────────────────────────────────────────────────┘         │
│                            │                                     │
│                            ▼                                     │
│  ┌────────────────────────────────────────────────────┐         │
│  │ 🎬 PASO 3: GENERAR OUTRO                           │         │
│  │    ├─ Crear texto de despedida                     │         │
│  │    ├─ Convertir a audio (voz: onyx)                │         │
│  │    └─ [Opcional] Añadir música de salida           │         │
│  └────────────────────────────────────────────────────┘         │
│                            │                                     │
│                            ▼                                     │
│  ┌────────────────────────────────────────────────────┐         │
│  │ 🔊 PASO 4: COMBINAR AUDIO                          │         │
│  │    ├─ Unir todos los segmentos                     │         │
│  │    ├─ Normalizar volumen                           │         │
│  │    ├─ Comprimir dinámicamente                      │         │
│  │    └─ Exportar a MP3 (192 kbps)                    │         │
│  └────────────────────────────────────────────────────┘         │
│                            │                                     │
│                            ▼                                     │
│  ┌────────────────────────────────────────────────────┐         │
│  │ 🏷️ PASO 5: AGREGAR METADATOS                      │         │
│  │    ├─ Título del episodio                          │         │
│  │    ├─ Artista / Álbum                              │         │
│  │    ├─ Fecha                                        │         │
│  │    ├─ Género                                       │         │
│  │    └─ [Opcional] Portada (imagen)                  │         │
│  └────────────────────────────────────────────────────┘         │
│                            │                                     │
│                            ▼                                     │
│  ┌────────────────────────────────────────────────────┐         │
│  │ 🧹 PASO 6: LIMPIEZA                                │         │
│  │    └─ Eliminar archivos temporales                 │         │
│  └────────────────────────────────────────────────────┘         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│              SALIDA: podcast_episodio_YYYY-MM-DD.mp3            │
│                                                                  │
│  📊 Características:                                             │
│  ├─ Duración: ~2-3 min por noticia                              │
│  ├─ Formato: MP3 a 192 kbps                                     │
│  ├─ Sample rate: 44.1 kHz                                       │
│  ├─ Voces: Múltiples (host + narrator)                          │
│  ├─ Estructura: Intro → Noticias → Outro                        │
│  └─ Metadatos: Completos con portada                            │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🎭 Ejemplo de Episodio Real

```
🎵 [Música intro - 2s]

🎤 ONYX (Host):
"¡Bienvenidos a Noticias del Día! Hoy es 29 de octubre de 2025.
En este episodio cubriremos 3 historias importantes..."

⏸️ [Pausa - 1s]

📰 NOTICIA 1
─────────────────────────────────────────────────────────
🎤 NOVA (Narrator - Intro):
"Comenzamos con una noticia que ha captado la atención 
internacional..."

⏸️ [Pausa - 0.5s]

🎤 NOVA (Narrator - Cuerpo):
"[Desarrollo completo de la noticia con detalles...]"

⏸️ [Pausa - 0.5s]

🎤 NOVA (Narrator - Cierre):
"Este desarrollo tendrá importantes implicaciones para..."

⏸️ [Pausa - 1s]

🎤 ONYX (Host):
"Continuamos."

⏸️ [Pausa - 1s]

📰 NOTICIA 2
─────────────────────────────────────────────────────────
[Se repite el patrón...]

⏸️ [Pausa - 1s]

🎤 ONYX (Host):
"Y esto ha sido todo por hoy, 29 de octubre.
Gracias por escuchar Noticias del Día..."

🎵 [Música outro - 2s]
```

---

## ⏱️ Timing Estimado

Para un episodio con 5 noticias:

| Fase | Tiempo | Descripción |
|------|--------|-------------|
| Clasificación | 30-60s | Gemini analiza URLs |
| Extracción | 2-3 min | Descarga + resumen con IA |
| Generar guiones | 1-2 min | Gemini mejora cada noticia |
| Conversión TTS | 3-5 min | OpenAI genera todos los audios |
| Postprocesamiento | 10-30s | Combinar + normalizar |
| **TOTAL** | **~7-12 min** | Pipeline completo |

---

## 💰 Costos Estimados (por episodio)

### OpenAI TTS (gpt-4o-mini-tts)
- $15 por 1 millón de caracteres
- Episodio típico: ~3,000 caracteres
- **Costo por episodio: ~$0.05**

### Gemini API
- Clasificación: 1 llamada con ~100 URLs
- Resúmenes: 5 llamadas (una por noticia)
- Guiones mejorados: 5 llamadas
- **Costo por episodio: ~$0.02-0.05**

### Total por episodio: **~$0.07-0.10**

---

## 🔄 Comparación: Antes vs Después

### ❌ ANTES (text_to_speach.py)
```
Noticia 1 → audio1.mp3
Noticia 2 → audio2.mp3
Noticia 3 → audio3.mp3
```
- Audios separados
- Sin estructura
- Voz monotona
- Sin intro/outro
- Archivos individuales

### ✅ DESPUÉS (podcast_builder.py)
```
[Intro + N1 + N2 + N3 + Outro] → episodio_completo.mp3
```
- Episodio unificado
- Estructura profesional
- Múltiples voces
- Intro/outro automáticos
- Listo para publicar

---

## 🎯 Casos de Uso

1. **Podcast Personal**: Mantenerte informado mientras haces ejercicio
2. **Newsletter de Audio**: Enviar episodios a suscriptores
3. **Contenido para Redes**: Clips de audio para Instagram/TikTok
4. **Accesibilidad**: Personas con discapacidad visual
5. **Aprendizaje de Idiomas**: Escuchar noticias en español
6. **Ahorro de Tiempo**: Consumir noticias mientras conduces

---

## 🚀 Próximos Pasos Sugeridos

1. ✅ Implementar sistema de caché de audios
2. ✅ Agregar música de intro/outro
3. ✅ Crear feed RSS automático
4. ✅ Integrar con plataformas de podcast (Spotify, Apple)
5. ✅ Dashboard web para gestionar episodios
6. ✅ Sistema de programación (cron/scheduler)
7. ✅ Análisis de sentimiento para ajustar tono
8. ✅ Generación de portadas con IA
9. ✅ Transcripciones incluidas
10. ✅ Múltiples idiomas

---

## 📝 Notas Técnicas

### Límites de OpenAI TTS
- Máximo 4096 caracteres por request
- El sistema divide automáticamente textos largos
- Rate limit: ~50 requests/minuto

### Calidad de Audio
- Bitrate: 192 kbps (óptimo para podcast)
- Sample rate: 44.1 kHz (estándar CD)
- Formato: MP3 (compatible universal)

### Archivos Temporales
- Se crean en `/podcasts/temp/`
- Se eliminan automáticamente al finalizar
- Útiles para debug si se desactiva la limpieza
