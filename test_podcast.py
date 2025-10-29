"""
Script de prueba rápida del sistema de podcast.
Usa noticias ya descargadas para no gastar créditos en la fase de extracción.
"""

import os
import json
from podcast_builder import PodcastEpisode, create_podcast_from_articles
from datetime import datetime


def test_with_existing_articles():
    """
    Prueba el podcast builder con los artículos que ya tienes descargados.
    """
    print("=" * 70)
    print("🧪 MODO DE PRUEBA - PODCAST BUILDER")
    print("=" * 70)
    print("\nEste script usará los artículos JSON existentes para generar un podcast")
    print("sin necesidad de descargar nuevas noticias.\n")
    
    # Buscar artículos JSON en la carpeta articulos/
    articulos_folder = "articulos"
    article_files = []
    
    if os.path.exists(articulos_folder):
        for filename in os.listdir(articulos_folder):
            if filename.endswith('.json'):
                article_files.append(os.path.join(articulos_folder, filename))
    
    if not article_files:
        print("❌ No se encontraron artículos JSON en la carpeta 'articulos/'")
        print("\nPor favor, ejecuta primero:")
        print("  python main.py")
        print("\nO coloca archivos JSON de noticias en 'articulos/'")
        return
    
    print(f"✓ Encontrados {len(article_files)} artículos:")
    for i, file in enumerate(article_files, 1):
        # Mostrar solo el nombre del archivo
        print(f"  {i}. {os.path.basename(file)}")
    
    # Preguntar cuántas noticias usar
    print(f"\n¿Cuántas noticias quieres incluir en el podcast? (1-{len(article_files)})")
    print("Recomendación: 2-3 para pruebas rápidas")
    try:
        num_noticias = int(input("Cantidad (Enter para todas): ").strip() or str(len(article_files)))
        num_noticias = min(num_noticias, len(article_files))
    except:
        num_noticias = len(article_files)
    
    selected_files = article_files[:num_noticias]
    
    print(f"\n📊 Configuración:")
    print(f"  • Noticias a procesar: {len(selected_files)}")
    print(f"  • Tiempo estimado: ~{len(selected_files) * 2} minutos")
    print(f"  • Costo estimado: ~$0.{len(selected_files) * 2:02d}")
    
    input("\n⏸️  Presiona Enter para continuar o Ctrl+C para cancelar...")
    
    # Generar el podcast
    print("\n🚀 Iniciando generación del podcast...\n")
    
    try:
        podcast_path = create_podcast_from_articles(
            selected_files,
            output_folder="podcasts"
        )
        
        if podcast_path:
            print("\n" + "=" * 70)
            print("🎉 ¡ÉXITO! Podcast generado correctamente")
            print("=" * 70)
            print(f"\n📁 Ubicación: {podcast_path}")
            print(f"📊 Noticias incluidas: {len(selected_files)}")
            
            # Mostrar información del archivo
            if os.path.exists(podcast_path):
                size_mb = os.path.getsize(podcast_path) / (1024 * 1024)
                print(f"💾 Tamaño: {size_mb:.2f} MB")
            
            print("\n🎧 Para escuchar:")
            print(f"   open {podcast_path}")
            print("\n✨ Tips:")
            print("   • Revisa la calidad de las voces")
            print("   • Ajusta velocidad si es necesario")
            print("   • Prueba con diferentes números de noticias")
            
        else:
            print("\n❌ Error: No se pudo generar el podcast")
            
    except KeyboardInterrupt:
        print("\n\n⚠️ Proceso cancelado por el usuario")
    except Exception as e:
        print(f"\n❌ Error durante la generación: {e}")
        import traceback
        traceback.print_exc()


def test_custom_voices():
    """
    Prueba con configuración personalizada de voces.
    """
    print("\n🎭 MODO AVANZADO: Prueba de Voces Personalizadas\n")
    
    # Cargar un artículo de prueba
    articulos_folder = "articulos"
    article_files = [
        os.path.join(articulos_folder, f) 
        for f in os.listdir(articulos_folder) 
        if f.endswith('.json')
    ][:1]  # Solo 1 para prueba rápida
    
    if not article_files:
        print("❌ No hay artículos disponibles")
        return
    
    # Cargar noticia
    with open(article_files[0], 'r', encoding='utf-8') as f:
        noticia = json.load(f)
    
    # Configurar voces disponibles
    voces_disponibles = {
        "1": ("alloy", "Neutral, versátil"),
        "2": ("echo", "Masculina"),
        "3": ("fable", "Neutral cálida"),
        "4": ("onyx", "Masculina profunda"),
        "5": ("nova", "Femenina clara"),
        "6": ("shimmer", "Femenina suave")
    }
    
    print("Voces disponibles:")
    for key, (voz, desc) in voces_disponibles.items():
        print(f"  {key}. {voz:10} - {desc}")
    
    print("\nSelecciona voz para el HOST (Enter para 'onyx'): ")
    host_choice = input().strip() or "4"
    host_voice = voces_disponibles.get(host_choice, ("onyx", ""))[0]
    
    print("Selecciona voz para el NARRATOR (Enter para 'nova'): ")
    narrator_choice = input().strip() or "5"
    narrator_voice = voces_disponibles.get(narrator_choice, ("nova", ""))[0]
    
    # Crear episodio con voces personalizadas
    episode = PodcastEpisode([noticia], output_folder="podcasts/test")
    episode.voices = {
        "host": host_voice,
        "narrator": narrator_voice,
        "reporter": "alloy"
    }
    
    print(f"\n🎤 Configuración:")
    print(f"  Host: {host_voice}")
    print(f"  Narrator: {narrator_voice}")
    
    input("\n⏸️  Presiona Enter para generar...")
    
    podcast_path = episode.build_episode()
    
    if podcast_path:
        print(f"\n✅ Podcast de prueba: {podcast_path}")


def show_menu():
    """
    Muestra el menú principal.
    """
    while True:
        print("\n" + "=" * 70)
        print("🎙️  MENÚ DE PRUEBAS - PODCAST BUILDER")
        print("=" * 70)
        print("\n1. 🚀 Prueba rápida (usar artículos existentes)")
        print("2. 🎭 Prueba de voces personalizadas")
        print("3. 📖 Ver documentación")
        print("4. 🔍 Inspeccionar artículos disponibles")
        print("5. ❌ Salir")
        
        choice = input("\nSelecciona una opción (1-5): ").strip()
        
        if choice == "1":
            test_with_existing_articles()
        elif choice == "2":
            test_custom_voices()
        elif choice == "3":
            print("\n📖 Documentación disponible:")
            print("  • PODCAST_README.md - Guía completa")
            print("  • PODCAST_WORKFLOW.md - Diagrama del flujo")
            print("\n  Abre estos archivos para más información")
        elif choice == "4":
            articulos_folder = "articulos"
            if os.path.exists(articulos_folder):
                files = [f for f in os.listdir(articulos_folder) if f.endswith('.json')]
                print(f"\n📁 Artículos disponibles ({len(files)}):")
                for i, f in enumerate(files, 1):
                    # Cargar y mostrar título
                    try:
                        with open(os.path.join(articulos_folder, f), 'r') as file:
                            data = json.load(file)
                            titulo = data.get('título', 'Sin título')
                            print(f"  {i}. {titulo[:60]}")
                    except:
                        print(f"  {i}. {f}")
            else:
                print("\n❌ Carpeta 'articulos/' no encontrada")
        elif choice == "5":
            print("\n👋 ¡Hasta pronto!")
            break
        else:
            print("\n⚠️ Opción inválida")


if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║                                                                ║
    ║            🎙️  PODCAST BUILDER - MODO DE PRUEBA 🎙️            ║
    ║                                                                ║
    ║  Este script te permite probar el sistema de generación       ║
    ║  de podcasts sin necesidad de descargar nuevas noticias.      ║
    ║                                                                ║
    ╚════════════════════════════════════════════════════════════════╝
    """)
    
    try:
        show_menu()
    except KeyboardInterrupt:
        print("\n\n👋 Programa terminado")
