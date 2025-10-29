"""
Módulo para construir episodios de podcast profesionales a partir de noticias.
Incluye música de fondo, transiciones, múltiples voces y efectos de audio.
"""

from openai import OpenAI
from pydub import AudioSegment
from pydub.effects import normalize, compress_dynamic_range
from mutagen.mp3 import MP3
from mutagen.id3 import ID3, TIT2, TPE1, TALB, TDRC, APIC, TCON
from datetime import datetime
from dotenv import load_dotenv
import os
import json
import google.generativeai as genai

load_dotenv()
openai_client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


class PodcastEpisode:
    """
    Clase para construir episodios de podcast completos con múltiples noticias.
    """
    
    def __init__(self, noticias_data: list, fecha: str = None, output_folder: str = "podcasts", 
                 use_background_music: bool = False, music_volume: int = -20):
        """
        Inicializa un episodio de podcast.
        
        Args:
            noticias_data: Lista de diccionarios con las noticias procesadas
            fecha: Fecha del episodio (formato YYYY-MM-DD)
            output_folder: Carpeta donde guardar el episodio
            use_background_music: Si se debe añadir música de fondo
            music_volume: Volumen de la música de fondo en dB (valores negativos)
        """
        self.noticias = noticias_data
        self.fecha = fecha or datetime.now().strftime("%Y-%m-%d")
        self.output_folder = output_folder
        self.temp_folder = os.path.join(output_folder, "temp")
        self.use_background_music = use_background_music
        self.music_volume = music_volume
        
        # Configuración de voces
        self.voices = {
            "host": "onyx",        # Voz principal del presentador (masculina, profunda)
            "narrator": "nova",    # Voz para narrar noticias (femenina, clara)
            "reporter": "alloy",   # Voz alternativa (neutral)
        }
        
        # Crear carpetas si no existen
        os.makedirs(self.output_folder, exist_ok=True)
        os.makedirs(self.temp_folder, exist_ok=True)
        
        self.audio_segments = []
        
        # Música de fondo
        self.background_music = None
        if self.use_background_music:
            self._load_background_music()
    
    
    def _load_background_music(self):
        """
        Carga o genera música de fondo para el podcast.
        Busca archivos de música en la carpeta 'assets/music'.
        Si no encuentra, genera tonos de fondo suaves.
        """
        music_folder = "assets/music"
        
        # Buscar archivos de música disponibles
        if os.path.exists(music_folder):
            music_files = [f for f in os.listdir(music_folder) 
                          if f.endswith(('.mp3', '.wav', '.ogg'))]
            
            if music_files:
                # Usar el primer archivo encontrado
                music_path = os.path.join(music_folder, music_files[0])
                print(f"🎵 Cargando música de fondo: {music_files[0]}")
                
                try:
                    if music_path.endswith('.mp3'):
                        self.background_music = AudioSegment.from_mp3(music_path)
                    elif music_path.endswith('.wav'):
                        self.background_music = AudioSegment.from_wav(music_path)
                    elif music_path.endswith('.ogg'):
                        self.background_music = AudioSegment.from_ogg(music_path)
                    
                    print(f"✓ Música cargada exitosamente")
                    return
                except Exception as e:
                    print(f"⚠️ Error cargando música: {e}")
        
        # Si no hay música, crear un tono de fondo suave
        print("🎵 Generando tono de fondo ambiental...")
        self.background_music = self._generate_ambient_tone()
    
    
    def _generate_ambient_tone(self, duration_ms: int = 60000) -> AudioSegment:
        """
        Genera un tono ambiental suave para usar como música de fondo.
        
        Args:
            duration_ms: Duración del tono en milisegundos
        
        Returns:
            AudioSegment con el tono generado
        """
        from pydub.generators import Sine
        
        # Crear un tono suave y relajante (frecuencia baja)
        # Mezcla de varias frecuencias para crear un ambiente agradable
        tone1 = Sine(220).to_audio_segment(duration=duration_ms).apply_gain(-30)  # La (A)
        tone2 = Sine(330).to_audio_segment(duration=duration_ms).apply_gain(-35)  # Mi (E)
        tone3 = Sine(440).to_audio_segment(duration=duration_ms).apply_gain(-38)  # La (A) octava alta
        
        # Mezclar los tonos
        ambient = tone1.overlay(tone2).overlay(tone3)
        
        # Aplicar fade in y fade out para suavidad
        ambient = ambient.fade_in(2000).fade_out(2000)
        
        return ambient
    
    
    def _add_background_music_to_segment(self, voice_segment: AudioSegment) -> AudioSegment:
        """
        Añade música de fondo a un segmento de voz.
        
        Args:
            voice_segment: Segmento de audio con la voz
        
        Returns:
            AudioSegment con voz y música combinadas
        """
        if not self.background_music or not self.use_background_music:
            return voice_segment
        
        # Calcular duración necesaria
        voice_duration = len(voice_segment)
        
        # Si la música es más corta que la voz, repetirla
        music = self.background_music
        while len(music) < voice_duration:
            music = music + self.background_music
        
        # Recortar música a la duración de la voz
        music = music[:voice_duration]
        
        # Reducir volumen de la música
        music = music + self.music_volume
        
        # Aplicar fade in y fade out a la música
        music = music.fade_in(1000).fade_out(1000)
        
        # Combinar voz y música
        combined = voice_segment.overlay(music)
        
        return combined
    
    
    def generate_script_with_ai(self, noticia: dict) -> dict:
        """
        Usa Gemini para convertir una noticia en un guion de podcast natural.
        
        Args:
            noticia: Diccionario con los datos de la noticia
        
        Returns:
            Diccionario con el guion mejorado
        """
        model = genai.GenerativeModel("gemini-2.0-flash-exp")
        
        titulo = noticia.get("título", "Sin título")
        resumen = noticia.get("resumen", noticia.get("texto", ""))
        
        prompt = f"""
Eres un guionista experto de podcasts de noticias. Convierte esta noticia en un guion 
para podcast que suene natural, conversacional y profesional.

**NOTICIA:**
Título: {titulo}
Contenido: {resumen}

**INSTRUCCIONES:**
1. Crea una introducción enganchadora de 1-2 frases que capture la atención
2. Desarrolla el contenido principal de forma clara y periodística pero amigable
3. Incluye una transición/conclusión de 1 frase que conecte con el oyente
4. Usa un tono profesional pero accesible, como un periodista experimentado
5. NO uses emojis ni asteriscos
6. Devuelve SOLO un JSON con esta estructura exacta:

{{
    "intro": "Texto de introducción...",
    "cuerpo": "Contenido principal de la noticia...",
    "cierre": "Frase de cierre o transición..."
}}
"""
        
        try:
            response = model.generate_content(prompt)
            text = response.text.strip()
            
            # Extraer JSON de la respuesta
            import re
            match = re.search(r'\{.*\}', text, re.DOTALL)
            if match:
                script = json.loads(match.group())
                return script
            else:
                # Fallback si no se genera JSON válido
                return {
                    "intro": f"Nuestra siguiente noticia: {titulo}",
                    "cuerpo": resumen,
                    "cierre": "Continuamos con más información."
                }
        except Exception as e:
            print(f"Error generando guion con IA: {e}")
            return {
                "intro": f"Nuestra siguiente noticia: {titulo}",
                "cuerpo": resumen,
                "cierre": "Continuamos con más información."
            }
    
    
    def text_to_speech(self, text: str, voice: str = "alloy", filename: str = None) -> str:
        """
        Convierte texto a audio usando OpenAI TTS.
        
        Args:
            text: Texto a convertir
            voice: Voz a usar
            filename: Nombre del archivo de salida
        
        Returns:
            Ruta del archivo de audio generado
        """
        if not filename:
            filename = f"temp_{datetime.now().timestamp()}.mp3"
        
        filepath = os.path.join(self.temp_folder, filename)
        
        try:
            with openai_client.audio.speech.with_streaming_response.create(
                model="gpt-4o-mini-tts",
                voice=voice,
                input=text,
                speed=1.0
            ) as response:
                response.stream_to_file(filepath)
            
            print(f"✓ Audio generado: {filename}")
            return filepath
        
        except Exception as e:
            print(f"✗ Error generando audio: {e}")
            return None
    
    
    def generate_intro(self) -> AudioSegment:
        """
        Genera la introducción del episodio.
        
        Returns:
            AudioSegment con la intro completa
        """
        print("\n🎙️ Generando introducción del podcast...")
        
        fecha_legible = datetime.strptime(self.fecha, "%Y-%m-%d").strftime("%d de %B de %Y")
        num_noticias = len(self.noticias)
        
        # Obtener títulos para el preview
        titulos_preview = [n.get("título", "")[:50] for n in self.noticias[:3]]
        preview_text = ", ".join(titulos_preview)
        
        intro_text = f"""
¡Bienvenidos a Noticias del Día! Hoy es {fecha_legible}.
En este episodio cubriremos {num_noticias} historias importantes, incluyendo: {preview_text}, y más.
Comenzamos.
"""
        
        # Generar audio de intro con voz del host
        intro_audio_path = self.text_to_speech(
            intro_text, 
            voice=self.voices["host"], 
            filename="intro.mp3"
        )
        
        if not intro_audio_path:
            return None
        
        intro_audio = AudioSegment.from_mp3(intro_audio_path)
        
        return intro_audio
    
    
    def generate_news_segment(self, noticia: dict, index: int) -> AudioSegment:
        """
        Genera un segmento de audio para una noticia individual.
        
        Args:
            noticia: Diccionario con los datos de la noticia
            index: Número de la noticia en el episodio
        
        Returns:
            AudioSegment con la noticia completa
        """
        print(f"\n📰 Generando segmento {index}: {noticia.get('título', 'Sin título')[:50]}...")
        
        # Generar guion mejorado con IA
        script = self.generate_script_with_ai(noticia)
        
        segments = []
        
        # 1. Intro de la noticia (voz del narrator)
        intro_path = self.text_to_speech(
            script["intro"],
            voice=self.voices["narrator"],
            filename=f"news_{index}_intro.mp3"
        )
        if intro_path:
            segments.append(AudioSegment.from_mp3(intro_path))
            segments.append(AudioSegment.silent(duration=500))  # Pausa de 0.5s
        
        # 2. Cuerpo de la noticia (voz del narrator)
        body_path = self.text_to_speech(
            script["cuerpo"],
            voice=self.voices["narrator"],
            filename=f"news_{index}_body.mp3"
        )
        if body_path:
            segments.append(AudioSegment.from_mp3(body_path))
            segments.append(AudioSegment.silent(duration=500))
        
        # 3. Cierre de la noticia (voz del narrator)
        outro_path = self.text_to_speech(
            script["cierre"],
            voice=self.voices["narrator"],
            filename=f"news_{index}_outro.mp3"
        )
        if outro_path:
            segments.append(AudioSegment.from_mp3(outro_path))
            segments.append(AudioSegment.silent(duration=1000))  # Pausa más larga entre noticias
        
        # Combinar todos los segmentos
        combined = segments[0]
        for seg in segments[1:]:
            combined += seg
        
        return combined
    
    
    def generate_transition(self, text: str = None) -> AudioSegment:
        """
        Genera una transición corta entre secciones.
        
        Args:
            text: Texto opcional para la transición
        
        Returns:
            AudioSegment con la transición
        """
        if not text:
            return AudioSegment.silent(duration=1500)
        
        trans_path = self.text_to_speech(
            text,
            voice=self.voices["host"],
            filename=f"transition_{datetime.now().timestamp()}.mp3"
        )
        
        if trans_path:
            return AudioSegment.from_mp3(trans_path)
        return AudioSegment.silent(duration=1500)
    
    
    def generate_outro(self) -> AudioSegment:
        """
        Genera el cierre del episodio.
        
        Returns:
            AudioSegment con el outro completo
        """
        print("\n🎙️ Generando cierre del podcast...")
        
        fecha_legible = datetime.strptime(self.fecha, "%Y-%m-%d").strftime("%d de %B")
        
        outro_text = f"""
Y esto ha sido todo por hoy, {fecha_legible}.
Gracias por escuchar Noticias del Día. 
Nos vemos en el próximo episodio con más información actualizada.
Hasta pronto.
"""
        
        outro_audio_path = self.text_to_speech(
            outro_text,
            voice=self.voices["host"],
            filename="outro.mp3"
        )
        
        if not outro_audio_path:
            return None
        
        outro_audio = AudioSegment.from_mp3(outro_audio_path)
        
        return outro_audio
    
    
    def combine_audio(self) -> str:
        """
        Combina todos los segmentos de audio en un episodio completo.
        
        Returns:
            Ruta del archivo de episodio final
        """
        print("\n🔊 Combinando todos los segmentos de audio...")
        
        # 1. Intro
        intro = self.generate_intro()
        if intro:
            self.audio_segments.append(intro)
            self.audio_segments.append(AudioSegment.silent(duration=1000))
        
        # 2. Noticias
        for i, noticia in enumerate(self.noticias, 1):
            news_segment = self.generate_news_segment(noticia, i)
            if news_segment:
                self.audio_segments.append(news_segment)
                
                # Agregar transición entre noticias (excepto después de la última)
                if i < len(self.noticias):
                    transition = self.generate_transition("Continuamos.")
                    self.audio_segments.append(transition)
        
        # 3. Outro
        outro = self.generate_outro()
        if outro:
            self.audio_segments.append(AudioSegment.silent(duration=1000))
            self.audio_segments.append(outro)
        
        # Combinar todos los segmentos
        print("\n🎵 Uniendo segmentos...")
        final_audio = self.audio_segments[0]
        for segment in self.audio_segments[1:]:
            final_audio += segment
        
        # Aplicar música de fondo al episodio completo si está activada
        if self.use_background_music:
            print("🎵 Añadiendo música de fondo al episodio completo...")
            final_audio = self._add_background_music_to_segment(final_audio)
        
        # Aplicar postprocesamiento
        print("🎛️ Aplicando postprocesamiento...")
        final_audio = normalize(final_audio)  # Normalizar volumen
        final_audio = compress_dynamic_range(final_audio)  # Compresión dinámica
        
        # Guardar episodio final
        output_filename = f"podcast_episodio_{self.fecha}.mp3"
        output_path = os.path.join(self.output_folder, output_filename)
        
        print(f"💾 Exportando episodio final a {output_filename}...")
        final_audio.export(
            output_path,
            format="mp3",
            bitrate="192k",
            parameters=["-ar", "44100"]  # Sample rate
        )
        
        print(f"✅ Episodio creado exitosamente: {output_path}")
        print(f"⏱️ Duración total: {len(final_audio) / 1000 / 60:.2f} minutos")
        
        return output_path
    
    
    def add_metadata(self, audio_path: str, cover_image_path: str = None):
        """
        Agrega metadatos ID3 al archivo de audio.
        
        Args:
            audio_path: Ruta del archivo de audio
            cover_image_path: Ruta de la imagen de portada (opcional)
        """
        print("\n🏷️ Agregando metadatos al episodio...")
        
        try:
            audio = MP3(audio_path, ID3=ID3)
            
            # Agregar tags
            audio.tags.add(TIT2(encoding=3, text=f"Noticias del Día - {self.fecha}"))
            audio.tags.add(TPE1(encoding=3, text="Podcast de Noticias"))
            audio.tags.add(TALB(encoding=3, text="Noticias del Día"))
            audio.tags.add(TDRC(encoding=3, text=self.fecha))
            audio.tags.add(TCON(encoding=3, text="News & Politics"))
            
            # Agregar portada si existe
            if cover_image_path and os.path.exists(cover_image_path):
                with open(cover_image_path, 'rb') as img_file:
                    audio.tags.add(
                        APIC(
                            encoding=3,
                            mime='image/jpeg',
                            type=3,
                            desc='Cover',
                            data=img_file.read()
                        )
                    )
                print("✓ Portada agregada")
            
            audio.save()
            print("✓ Metadatos agregados exitosamente")
            
        except Exception as e:
            print(f"✗ Error agregando metadatos: {e}")
    
    
    def build_episode(self, add_metadata: bool = True, cover_image: str = None) -> str:
        """
        Construye el episodio completo de podcast.
        
        Args:
            add_metadata: Si se deben agregar metadatos
            cover_image: Ruta de la imagen de portada
        
        Returns:
            Ruta del episodio final
        """
        print("=" * 60)
        print(f"🎙️ INICIANDO CONSTRUCCIÓN DE PODCAST - {self.fecha}")
        print(f"📊 Noticias a procesar: {len(self.noticias)}")
        if self.use_background_music:
            print(f"🎵 Música de fondo: ACTIVADA (volumen: {self.music_volume}dB)")
        print("=" * 60)
        
        # Combinar todos los audios
        episode_path = self.combine_audio()
        
        # Agregar metadatos si se solicita
        if add_metadata:
            self.add_metadata(episode_path, cover_image)
        
        # Limpiar archivos temporales
        self.cleanup_temp_files()
        
        print("\n" + "=" * 60)
        print(f"🎉 ¡EPISODIO COMPLETADO!")
        print(f"📁 Ubicación: {episode_path}")
        print("=" * 60)
        
        return episode_path
    
    
    def cleanup_temp_files(self):
        """
        Limpia los archivos temporales generados durante la construcción.
        """
        print("\n🧹 Limpiando archivos temporales...")
        
        try:
            for filename in os.listdir(self.temp_folder):
                file_path = os.path.join(self.temp_folder, filename)
                if os.path.isfile(file_path):
                    os.remove(file_path)
            
            # Intentar eliminar la carpeta temp si está vacía
            if not os.listdir(self.temp_folder):
                os.rmdir(self.temp_folder)
            
            print("✓ Archivos temporales eliminados")
        
        except Exception as e:
            print(f"⚠️ Advertencia al limpiar archivos: {e}")


# Función auxiliar para usar desde main.py
def create_podcast_from_articles(article_paths: list, output_folder: str = "podcasts",
                                use_background_music: bool = False, music_volume: int = -20) -> str:
    """
    Función auxiliar para crear un podcast desde una lista de rutas de artículos JSON.
    
    Args:
        article_paths: Lista de rutas a archivos JSON con noticias
        output_folder: Carpeta de salida para el podcast
        use_background_music: Si se debe añadir música de fondo
        music_volume: Volumen de la música de fondo en dB
    
    Returns:
        Ruta del episodio de podcast generado
    """
    # Cargar datos de las noticias
    noticias_data = []
    for path in article_paths:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                noticia = json.load(f)
                noticias_data.append(noticia)
        except Exception as e:
            print(f"Error cargando {path}: {e}")
    
    if not noticias_data:
        print("No hay noticias para procesar")
        return None
    
    # Crear y construir el episodio
    episode = PodcastEpisode(
        noticias_data, 
        output_folder=output_folder,
        use_background_music=use_background_music,
        music_volume=music_volume
    )
    podcast_path = episode.build_episode()
    
    return podcast_path


if __name__ == "__main__":
    # Ejemplo de uso
    print("🎙️ Módulo de Construcción de Podcast")
    print("Este módulo debe ser importado desde main.py")
    print("\nEjemplo de uso:")
    print("""
    from podcast_builder import create_podcast_from_articles
    
    article_paths = ['articulos/noticia1.json', 'articulos/noticia2.json']
    podcast_path = create_podcast_from_articles(
        article_paths, 
        use_background_music=True,
        music_volume=-20
    )
    """)
