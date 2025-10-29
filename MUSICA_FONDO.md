# 🎵 Guía de Música de Fondo para Podcasts

## ✨ Nueva Funcionalidad Agregada

Ahora tu proyecto de podcast puede incluir **música de fondo** durante todo el episodio, creando una experiencia más profesional y envolvente.

---

## 🚀 Cómo Usar

### Opción 1: Con Archivo de Música Propio

1. **Coloca tu archivo de música** en la carpeta `assets/music/`
   - Formatos soportados: `.mp3`, `.wav`, `.ogg`
   - Ejemplo: `assets/music/background.mp3`

2. **Ejecuta el script** con música activada:
   ```bash
   python main_podcast.py
   ```

3. Cuando se te pregunte **"¿Deseas añadir música de fondo al podcast?"**, responde `s`

4. **Selecciona el volumen** de la música:
   - `-30`: Muy suave (casi imperceptible)
   - `-20`: Medio (recomendado) ✅
   - `-10`: Alto (puede competir con la voz)

### Opción 2: Con Tono Ambiental Generado

Si **NO** colocas ningún archivo de música en `assets/music/`, el sistema generará automáticamente un **tono ambiental suave** que sirve como música de fondo sutil.

---

## 🎼 Dónde Conseguir Música Libre de Derechos

### Sitios Recomendados:

1. **Pixabay** (Gratis)
   - https://pixabay.com/music/
   - Sin atribución requerida
   - Ideal para podcasts

2. **YouTube Audio Library** (Gratis)
   - https://studio.youtube.com/
   - Música libre de copyright
   - Busca "Ambient" o "Background"

3. **Incompetech** (Gratis con atribución)
   - https://incompetech.com/
   - Por Kevin MacLeod
   - Gran variedad de géneros

4. **Bensound** (Gratis con atribución)
   - https://www.bensound.com/
   - Música profesional
   - Categoría "Corporate" es ideal para noticias

5. **Free Music Archive** (Gratis)
   - https://freemusicarchive.org/
   - Variedad de licencias Creative Commons

### 🎯 Recomendaciones para Podcasts de Noticias:

- **Género**: Ambient, Corporate, Cinematic suave
- **Tempo**: Lento a medio (60-100 BPM)
- **Instrumentación**: Piano, cuerdas, pads sintéticos
- **Sin voces**: Solo instrumental
- **Duración**: Al menos 1-2 minutos (se repetirá automáticamente)

---

## ⚙️ Configuración Avanzada

### Desde el Código

Puedes llamar directamente la función con parámetros personalizados:

```python
from main_podcast import main_with_podcast

article_paths, podcast_path = main_with_podcast(
    url="https://rpp.pe",
    analysis_limit=100,
    top_n=5,
    use_background_music=True,    # Activar música
    music_volume=-20               # Volumen en dB
)
```

### Ajustar Volumen

El parámetro `music_volume` acepta valores negativos en decibeles (dB):

- **-30 dB**: Muy suave, apenas perceptible
- **-25 dB**: Suave, sutil
- **-20 dB**: Medio, equilibrado ✅ (recomendado)
- **-15 dB**: Notable, presente
- **-10 dB**: Alto, puede distraer

**Tip**: Empieza con `-20` y ajusta según tu preferencia.

---

## 📁 Estructura de Carpetas

```
texto_voz/
├── assets/
│   └── music/
│       ├── background.mp3      # Tu música aquí
│       ├── ambient.wav         # Múltiples archivos OK
│       └── news_theme.ogg      # Usará el primero que encuentre
├── articulos/
├── audio/
├── podcasts/
└── main_podcast.py
```

---

## 🎨 Cómo Funciona Internamente

1. **Carga**: El sistema busca archivos de música en `assets/music/`
2. **Repetición**: Si la música es más corta que el podcast, se repite automáticamente
3. **Mezcla**: La música se superpone a la voz con el volumen especificado
4. **Fade**: Se aplican fade-in y fade-out para transiciones suaves
5. **Normalización**: Al final se normaliza todo el audio para calidad consistente

---

## 🐛 Solución de Problemas

### La música no se carga

- **Verifica** que el archivo esté en `assets/music/`
- **Confirma** que el formato es `.mp3`, `.wav` o `.ogg`
- **Revisa** los permisos del archivo

### La música está muy alta/baja

- Ajusta el parámetro `music_volume`
- Prueba con diferentes valores: `-30`, `-25`, `-20`, `-15`, `-10`

### No quiero música en este podcast

- Responde `n` cuando se te pregunte
- O llama la función con `use_background_music=False`

### La música se corta o suena mal

- Usa archivos de música de buena calidad (128kbps o superior)
- Evita archivos muy cortos (menos de 30 segundos)
- Asegúrate que el archivo no esté corrupto

---

## 💡 Tips Profesionales

1. **Consistencia**: Usa la misma música para todos los episodios de tu serie
2. **Volumen**: La música debe complementar, no competir con la voz
3. **Género**: Música ambiental funciona mejor que música con melodías complejas
4. **Licencias**: Siempre verifica que tienes derecho a usar la música
5. **Testing**: Prueba con diferentes volúmenes hasta encontrar el balance perfecto

---

## 📊 Ejemplos de Uso

### Podcast Formal (Noticias)
```python
use_background_music=True
music_volume=-25  # Muy sutil
```
Música sugerida: Corporate, Ambient suave

### Podcast Dinámico (Deportes)
```python
use_background_music=True
music_volume=-20  # Medio
```
Música sugerida: Upbeat, Energética

### Podcast Serio (Análisis)
```python
use_background_music=True
music_volume=-30  # Apenas perceptible
```
Música sugerida: Minimal, Cinematic

---

## 🎓 Recursos Adicionales

- **Tutorial de Audio**: https://pydub.com/
- **Teoría de Mezcla**: https://www.sweetwater.com/insync/mixing-guide/
- **Música Libre**: https://creativecommons.org/about/program-areas/arts-culture/arts-culture-resources/legalmusicforvideos/

---

## 🆘 Soporte

Si encuentras algún problema o tienes sugerencias, revisa los logs del programa o contacta al desarrollador del proyecto.

**¡Disfruta creando podcasts profesionales con música de fondo!** 🎙️🎵
