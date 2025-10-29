# 🎯 Ejemplos de Uso Avanzado

## Tabla de Contenidos
1. [Personalización de Voces](#1-personalización-de-voces)
2. [Ajuste de Velocidad y Tono](#2-ajuste-de-velocidad-y-tono)
3. [Agregar Música de Fondo](#3-agregar-música-de-fondo)
4. [Crear Múltiples Versiones](#4-crear-múltiples-versiones)
5. [Integrar con Scheduler](#5-integrar-con-scheduler)
6. [Generar Feed RSS](#6-generar-feed-rss)
7. [Optimizar Costos](#7-optimizar-costos)
8. [Pipeline Completo Automatizado](#8-pipeline-completo-automatizado)

---

## 1. Personalización de Voces

### Ejemplo: Podcast con 3 voces diferentes

```python
from podcast_builder import PodcastEpisode
import json

# Cargar noticias
with open('articulos/noticia1.json', 'r') as f:
    noticia1 = json.load(f)
with open('articulos/noticia2.json', 'r') as f:
    noticia2 = json.load(f)
with open('articulos/noticia3.json', 'r') as f:
    noticia3 = json.load(f)

noticias = [noticia1, noticia2, noticia3]

# Crear episodio
episode = PodcastEpisode(noticias)

# Configurar voces personalizadas
episode.voices = {
    "host": "echo",       # Voz masculina para presentador
    "narrator": "shimmer", # Voz femenina suave para noticias
    "reporter": "fable"   # Voz neutral para reportes
}

# Generar podcast
podcast = episode.build_episode()
print(f"Podcast con voces personalizadas: {podcast}")
```

### Ejemplo: Cambiar voz según categoría de noticia

```python
from podcast_builder import PodcastEpisode

class SmartPodcastEpisode(PodcastEpisode):
    def generate_news_segment(self, noticia, index):
        # Determinar voz según categoría
        categoria = noticia.get('categoria', 'general').lower()
        
        if 'política' in categoria:
            self.voices["narrator"] = "onyx"  # Voz seria
        elif 'deportes' in categoria:
            self.voices["narrator"] = "echo"  # Voz energética
        elif 'tecnología' in categoria:
            self.voices["narrator"] = "nova"  # Voz moderna
        else:
            self.voices["narrator"] = "alloy" # Voz neutral
        
        # Llamar al método original
        return super().generate_news_segment(noticia, index)

# Usar la clase personalizada
episode = SmartPodcastEpisode(noticias)
podcast = episode.build_episode()
```

---

## 2. Ajuste de Velocidad y Tono

### Ejemplo: Podcast más rápido para noticias breves

```python
from podcast_builder import PodcastEpisode

class FastPodcastEpisode(PodcastEpisode):
    def text_to_speech(self, text, voice="alloy", filename=None):
        """Versión acelerada para noticias breves"""
        if not filename:
            filename = f"temp_{datetime.now().timestamp()}.mp3"
        
        filepath = os.path.join(self.temp_folder, filename)
        
        with openai_client.audio.speech.with_streaming_response.create(
            model="gpt-4o-mini-tts",
            voice=voice,
            input=text,
            speed=1.25  # 25% más rápido
        ) as response:
            response.stream_to_file(filepath)
        
        return filepath

# Uso
episode = FastPodcastEpisode(noticias)
podcast = episode.build_episode()
```

### Ejemplo: Velocidad variable según tipo de contenido

```python
class VariableSpeedPodcast(PodcastEpisode):
    def generate_intro(self):
        # Intro más lenta para claridad
        self.current_speed = 0.9
        return super().generate_intro()
    
    def generate_news_segment(self, noticia, index):
        # Noticias a velocidad normal
        self.current_speed = 1.0
        return super().generate_news_segment(noticia, index)
    
    def generate_outro(self):
        # Outro más lenta para cierre
        self.current_speed = 0.95
        return super().generate_outro()
    
    def text_to_speech(self, text, voice="alloy", filename=None):
        # Usar velocidad actual
        speed = getattr(self, 'current_speed', 1.0)
        # ... resto del código con speed=speed
```

---

## 3. Agregar Música de Fondo

### Ejemplo: Intro con música

```python
from pydub import AudioSegment
from podcast_builder import PodcastEpisode

class MusicPodcastEpisode(PodcastEpisode):
    def generate_intro(self):
        # Generar audio de voz
        intro_voice = super().generate_intro()
        
        # Cargar música de intro
        intro_music_path = "assets/intro_music.mp3"
        if os.path.exists(intro_music_path):
            music = AudioSegment.from_mp3(intro_music_path)
            
            # Ajustar duración de música a la voz
            if len(music) < len(intro_voice):
                # Repetir música si es muy corta
                repetitions = (len(intro_voice) // len(music)) + 1
                music = music * repetitions
            
            # Cortar música a la duración de la voz
            music = music[:len(intro_voice)]
            
            # Reducir volumen de música (background)
            music = music - 18  # -18 dB
            
            # Mezclar voz con música
            intro_with_music = music.overlay(intro_voice)
            
            return intro_with_music
        
        return intro_voice

# Uso
episode = MusicPodcastEpisode(noticias)
podcast = episode.build_episode()
```

### Ejemplo: Jingles entre noticias

```python
class JinglePodcastEpisode(PodcastEpisode):
    def combine_audio(self):
        # Generar intro
        intro = self.generate_intro()
        if intro:
            self.audio_segments.append(intro)
        
        # Cargar jingle
        jingle_path = "assets/transition_jingle.mp3"
        jingle = None
        if os.path.exists(jingle_path):
            jingle = AudioSegment.from_mp3(jingle_path)[:2000]  # 2 segundos
        
        # Procesar noticias con jingles
        for i, noticia in enumerate(self.noticias, 1):
            news = self.generate_news_segment(noticia, i)
            if news:
                self.audio_segments.append(news)
                
                # Agregar jingle entre noticias
                if i < len(self.noticias) and jingle:
                    self.audio_segments.append(jingle)
        
        # Outro
        outro = self.generate_outro()
        if outro:
            self.audio_segments.append(outro)
        
        # Combinar todo
        return self._export_combined_audio()
```

---

## 4. Crear Múltiples Versiones

### Ejemplo: Versiones corta, media y larga

```python
from podcast_builder import PodcastEpisode

def create_multiple_versions(article_paths):
    """Crea 3 versiones del podcast con diferentes duraciones"""
    
    # Cargar todas las noticias
    noticias = []
    for path in article_paths:
        with open(path, 'r') as f:
            noticias.append(json.load(f))
    
    versions = []
    
    # Versión corta: solo títulos y resumen
    print("📻 Generando versión CORTA (headlines)...")
    short_noticias = []
    for n in noticias:
        short_noticias.append({
            'título': n['título'],
            'resumen': n['título'] + '. ' + n['resumen'][:100]  # Solo 100 caracteres
        })
    
    episode_short = PodcastEpisode(short_noticias, output_folder="podcasts/short")
    podcast_short = episode_short.build_episode()
    versions.append(('corta', podcast_short))
    
    # Versión media: resumen completo
    print("📻 Generando versión MEDIA (resúmenes)...")
    episode_medium = PodcastEpisode(noticias, output_folder="podcasts/medium")
    podcast_medium = episode_medium.build_episode()
    versions.append(('media', podcast_medium))
    
    # Versión larga: texto completo
    print("📻 Generando versión LARGA (completa)...")
    long_noticias = []
    for n in noticias:
        long_noticias.append({
            'título': n['título'],
            'resumen': n.get('texto', n['resumen'])  # Usar texto completo
        })
    
    episode_long = PodcastEpisode(long_noticias, output_folder="podcasts/long")
    podcast_long = episode_long.build_episode()
    versions.append(('larga', podcast_long))
    
    print("\n✅ Versiones generadas:")
    for version_name, path in versions:
        duration_min = AudioSegment.from_mp3(path).duration_seconds / 60
        print(f"  • {version_name.upper()}: {duration_min:.1f} min - {path}")
    
    return versions

# Uso
article_paths = ['articulos/n1.json', 'articulos/n2.json']
versions = create_multiple_versions(article_paths)
```

---

## 5. Integrar con Scheduler

### Ejemplo: Podcast diario automático

```python
import schedule
import time
from datetime import datetime
from main_podcast import main_with_podcast

def generate_daily_podcast():
    """Genera un podcast diario automáticamente"""
    print(f"\n🕐 {datetime.now()}: Iniciando generación de podcast diario...")
    
    portales = [
        "https://rpp.pe",
        "https://elcomercio.pe",
        "https://larepublica.pe"
    ]
    
    # Rotar entre portales cada día
    portal = portales[datetime.now().day % len(portales)]
    
    try:
        article_paths, podcast_path = main_with_podcast(
            portal,
            analysis_limit=100,
            top_n=5
        )
        
        if podcast_path:
            print(f"✅ Podcast diario generado: {podcast_path}")
            # Aquí podrías enviar email, subir a servidor, etc.
        else:
            print("❌ Error generando podcast diario")
    
    except Exception as e:
        print(f"❌ Error: {e}")

# Programar ejecución diaria a las 7:00 AM
schedule.every().day.at("07:00").do(generate_daily_podcast)

print("🤖 Scheduler iniciado. Generando podcast diario a las 7:00 AM...")
print("Presiona Ctrl+C para detener")

while True:
    schedule.run_pending()
    time.sleep(60)  # Revisar cada minuto
```

### Ejemplo: Podcast cada 6 horas

```python
import schedule
import time

def generate_podcast_6h():
    """Genera podcast cada 6 horas con noticias frescas"""
    from datetime import datetime
    
    hora = datetime.now().strftime("%H:%M")
    print(f"\n🕐 {hora}: Generando podcast...")
    
    # Tu lógica aquí
    main_with_podcast("https://rpp.pe", top_n=3)

# Programar cada 6 horas
schedule.every(6).hours.do(generate_podcast_6h)

print("🤖 Generando podcast cada 6 horas...")
while True:
    schedule.run_pending()
    time.sleep(60)
```

---

## 6. Generar Feed RSS

### Ejemplo: Crear feed RSS para podcast

```python
from feedgen.feed import FeedGenerator
import os
from datetime import datetime

def create_podcast_rss_feed(podcast_folder="podcasts", output_file="podcast_feed.xml"):
    """
    Genera un feed RSS compatible con Apple Podcasts y Spotify.
    """
    fg = FeedGenerator()
    
    # Configuración del podcast
    fg.title('Noticias del Día - Podcast Automático')
    fg.link(href='https://tu-dominio.com/podcast', rel='alternate')
    fg.description('Tu dosis diaria de noticias en formato audio')
    fg.language('es')
    fg.image('https://tu-dominio.com/podcast-cover.jpg')
    fg.author({'name': 'Tu Nombre', 'email': 'tu@email.com'})
    
    # Configuración específica de podcast
    fg.load_extension('podcast')
    fg.podcast.itunes_category('News & Politics')
    fg.podcast.itunes_explicit('no')
    fg.podcast.itunes_author('Tu Nombre')
    fg.podcast.itunes_summary('Noticias diarias convertidas a podcast automáticamente')
    
    # Agregar episodios
    podcast_files = sorted([
        f for f in os.listdir(podcast_folder) 
        if f.endswith('.mp3') and f.startswith('podcast_episodio_')
    ], reverse=True)  # Más recientes primero
    
    for podcast_file in podcast_files:
        filepath = os.path.join(podcast_folder, podcast_file)
        
        # Extraer fecha del nombre del archivo
        try:
            date_str = podcast_file.replace('podcast_episodio_', '').replace('.mp3', '')
            episode_date = datetime.strptime(date_str, '%Y-%m-%d')
        except:
            episode_date = datetime.now()
        
        # Obtener tamaño del archivo
        file_size = os.path.getsize(filepath)
        
        # Crear entrada del episodio
        fe = fg.add_entry()
        fe.id(f'https://tu-dominio.com/podcasts/{podcast_file}')
        fe.title(f'Noticias del Día - {episode_date.strftime("%d de %B, %Y")}')
        fe.description(f'Episodio de noticias del {episode_date.strftime("%d/%m/%Y")}')
        fe.enclosure(
            f'https://tu-dominio.com/podcasts/{podcast_file}',
            str(file_size),
            'audio/mpeg'
        )
        fe.published(episode_date)
    
    # Guardar feed
    fg.rss_file(output_file)
    print(f"✅ Feed RSS generado: {output_file}")
    print(f"📊 Episodios incluidos: {len(podcast_files)}")
    
    return output_file

# Uso
create_podcast_rss_feed()
```

---

## 7. Optimizar Costos

### Ejemplo: Cache de resúmenes para evitar regeneración

```python
import json
import hashlib

class CachedPodcastEpisode(PodcastEpisode):
    def __init__(self, *args, cache_folder="cache", **kwargs):
        super().__init__(*args, **kwargs)
        self.cache_folder = cache_folder
        os.makedirs(cache_folder, exist_ok=True)
    
    def generate_script_with_ai(self, noticia):
        # Crear hash del contenido para cache
        content = noticia.get('resumen', noticia.get('texto', ''))
        cache_key = hashlib.md5(content.encode()).hexdigest()
        cache_file = os.path.join(self.cache_folder, f"{cache_key}.json")
        
        # Verificar si existe en cache
        if os.path.exists(cache_file):
            print(f"  ✓ Guion encontrado en caché")
            with open(cache_file, 'r') as f:
                return json.load(f)
        
        # Generar con IA si no está en cache
        print(f"  ⚙️ Generando guion con IA...")
        script = super().generate_script_with_ai(noticia)
        
        # Guardar en cache
        with open(cache_file, 'w') as f:
            json.dump(script, f)
        
        return script

# Uso
episode = CachedPodcastEpisode(noticias)
podcast = episode.build_episode()
```

### Ejemplo: Reuso de audios generados

```python
class AudioCachedPodcast(PodcastEpisode):
    def text_to_speech(self, text, voice="alloy", filename=None):
        # Crear hash del texto + voz
        content_hash = hashlib.md5(f"{text}{voice}".encode()).hexdigest()
        cache_file = f"audio_cache/{content_hash}.mp3"
        
        # Verificar si ya existe
        if os.path.exists(cache_file):
            print(f"  ✓ Audio reutilizado desde caché")
            return cache_file
        
        # Generar nuevo audio
        print(f"  ⚙️ Generando nuevo audio...")
        new_audio = super().text_to_speech(text, voice, cache_file)
        return new_audio
```

---

## 8. Pipeline Completo Automatizado

### Ejemplo: Sistema completo con todas las mejoras

```python
#!/usr/bin/env python3
"""
Sistema completo de podcast automatizado con:
- Scheduler para ejecución diaria
- Cache de audios y guiones
- Feed RSS automático
- Múltiples voces
- Notificaciones por email
"""

import schedule
import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from classify_news import run_classification
from news import process_article
from podcast_builder import PodcastEpisode

class AutomatedPodcastSystem:
    def __init__(self):
        self.portales = [
            "https://rpp.pe",
            "https://elcomercio.pe"
        ]
        self.email_config = {
            'from': 'tu@email.com',
            'to': 'destinatario@email.com',
            'smtp_server': 'smtp.gmail.com',
            'smtp_port': 587,
            'password': 'tu_password_app'
        }
    
    def send_notification(self, subject, message):
        """Envía notificación por email"""
        try:
            msg = MIMEMultipart()
            msg['From'] = self.email_config['from']
            msg['To'] = self.email_config['to']
            msg['Subject'] = subject
            
            msg.attach(MIMEText(message, 'plain'))
            
            server = smtplib.SMTP(
                self.email_config['smtp_server'],
                self.email_config['smtp_port']
            )
            server.starttls()
            server.login(
                self.email_config['from'],
                self.email_config['password']
            )
            server.send_message(msg)
            server.quit()
            
            print("✉️ Notificación enviada")
        except Exception as e:
            print(f"⚠️ Error enviando email: {e}")
    
    def generate_daily_podcast(self):
        """Genera el podcast diario"""
        fecha = datetime.now().strftime("%Y-%m-%d")
        print(f"\n{'='*60}")
        print(f"🎙️ Generando podcast del {fecha}")
        print(f"{'='*60}\n")
        
        try:
            # 1. Obtener noticias
            portal = self.portales[datetime.now().day % len(self.portales)]
            print(f"📰 Portal: {portal}")
            
            noticias = run_classification(portal, analysis_limit=100, top_n=5)
            if not noticias:
                raise Exception("No se encontraron noticias")
            
            # 2. Procesar artículos
            article_paths = process_article(noticias)
            if not article_paths:
                raise Exception("Error procesando artículos")
            
            # 3. Generar podcast
            from podcast_builder import create_podcast_from_articles
            podcast_path = create_podcast_from_articles(article_paths)
            
            if not podcast_path:
                raise Exception("Error generando podcast")
            
            # 4. Actualizar RSS feed
            from feedgen.feed import FeedGenerator
            create_podcast_rss_feed()
            
            # 5. Enviar notificación
            message = f"""
            ✅ Podcast generado exitosamente
            
            Fecha: {fecha}
            Noticias: {len(noticias)}
            Archivo: {podcast_path}
            
            ¡Listo para escuchar!
            """
            self.send_notification(
                f"✅ Podcast del {fecha} listo",
                message
            )
            
            print(f"\n✅ Pipeline completado: {podcast_path}")
            
        except Exception as e:
            error_msg = f"❌ Error generando podcast: {str(e)}"
            print(error_msg)
            self.send_notification("❌ Error en podcast", error_msg)
    
    def start(self):
        """Inicia el sistema automatizado"""
        print("""
        ╔══════════════════════════════════════════════════════════════╗
        ║                                                              ║
        ║       🤖 SISTEMA AUTOMATIZADO DE PODCAST INICIADO 🤖         ║
        ║                                                              ║
        ║  Generación programada: Todos los días a las 7:00 AM        ║
        ║                                                              ║
        ╚══════════════════════════════════════════════════════════════╝
        """)
        
        # Programar ejecución diaria
        schedule.every().day.at("07:00").do(self.generate_daily_podcast)
        
        # También ejecutar inmediatamente para probar
        print("\n🔄 Ejecutando generación inicial...")
        self.generate_daily_podcast()
        
        print("\n⏰ Esperando próxima ejecución programada...")
        print("   Presiona Ctrl+C para detener\n")
        
        while True:
            schedule.run_pending()
            time.sleep(60)

# Ejecutar sistema
if __name__ == "__main__":
    system = AutomatedPodcastSystem()
    try:
        system.start()
    except KeyboardInterrupt:
        print("\n\n👋 Sistema detenido por el usuario")
```

---

## 💡 Tips Adicionales

### Monitoreo de Costos
```python
class CostTracker:
    def __init__(self):
        self.tts_chars = 0
        self.gemini_calls = 0
    
    def track_tts(self, text):
        self.tts_chars += len(text)
    
    def track_gemini(self):
        self.gemini_calls += 1
    
    def get_estimated_cost(self):
        tts_cost = (self.tts_chars / 1_000_000) * 15  # $15 por millón
        gemini_cost = self.gemini_calls * 0.01  # ~$0.01 por llamada
        return tts_cost + gemini_cost

# Usar en tu código
tracker = CostTracker()
# ... al generar audio
tracker.track_tts(text)
# ... al llamar Gemini
tracker.track_gemini()

print(f"💰 Costo estimado: ${tracker.get_estimated_cost():.4f}")
```

### Logging Avanzado
```python
import logging
from datetime import datetime

# Configurar logging
logging.basicConfig(
    filename=f'podcast_{datetime.now().strftime("%Y%m%d")}.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Usar en tu código
logging.info("Iniciando generación de podcast")
logging.error(f"Error: {e}")
```

---

¿Necesitas más ejemplos específicos para algún caso de uso? 🚀
