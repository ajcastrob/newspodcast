"""
Ejemplo de uso del módulo podcast_builder.py

Este archivo muestra cómo integrar la generación de podcasts en el flujo principal.
"""

from classify_news import run_classification
from news import process_article
from podcast_builder import create_podcast_from_articles


def main_with_podcast(url, analysis_limit=100, top_n=5):
    """
    Versión mejorada del main que genera un podcast completo.

    Args:
        url: URL del portal de noticias
        analysis_limit: Número de noticias a analizar
        top_n: Número de noticias relevantes a seleccionar

    Returns:
        Tupla con (lista de paths de artículos, path del podcast)
    """
    print("\n" + "=" * 60)
    print("🚀 INICIANDO PIPELINE DE NOTICIAS A PODCAST")
    print("=" * 60)

    # Paso 1: Clasificar noticias
    print("\n📊 PASO 1: Clasificando noticias...")
    if url:
        classified_news = run_classification(
            url, analysis_limit=analysis_limit, top_n=top_n
        )

        if not classified_news:
            print("❌ No se encontraron noticias relevantes.")
            return None, None
    else:
        print("❌ Ingrese un URL válido")
        return None, None

    # Paso 2: Procesar artículos
    print("\n📰 PASO 2: Procesando artículos...")
    article_paths = process_article(classified_news)

    if not article_paths:
        print("❌ No se pudieron procesar los artículos")
        return None, None

    # Paso 3: Crear podcast
    print("\n🎙️ PASO 3: Generando podcast profesional...")
    podcast_path = create_podcast_from_articles(article_paths, output_folder="podcasts")

    if podcast_path:
        print(f"\n✅ Pipeline completado exitosamente!")
        print(f"📁 Artículos guardados: {len(article_paths)}")
        print(f"🎧 Podcast disponible en: {podcast_path}")
    else:
        print("\n⚠️ Pipeline completado pero hubo problemas con el podcast")

    return article_paths, podcast_path


if __name__ == "__main__":
    print("🎙️ GENERADOR DE PODCAST DE NOTICIAS")
    print("-" * 60)
    print("Este script convierte noticias web en un podcast profesional")
    print("-" * 60)

    # Opción 1: Modo interactivo
    print("\n¿Deseas ingresar la URL manualmente? (s/n): ")
    manual = input().lower().strip()

    if manual == "s":
        print("\nIngrese el URL del portal de noticias: ")
        portal = input().strip()

        print("\n¿Cuántas noticias quieres en el podcast? (default: 5): ")
        try:
            top_n = int(input().strip() or "5")
        except:
            top_n = 5

        article_paths, podcast_path = main_with_podcast(
            portal, analysis_limit=100, top_n=top_n
        )

    # Opción 2: URLs pre-configuradas
    else:
        print("\nUsando URL por defecto...")
        portales_sugeridos = [
            "https://rpp.pe",
            "https://elcomercio.pe",
            "https://larepublica.pe",
        ]

        print("\nPortales disponibles:")
        for i, p in enumerate(portales_sugeridos, 1):
            print(f"{i}. {p}")

        print("\nSelecciona un portal (1-3) o Enter para RPP: ")
        choice = input().strip()

        if choice in ["1", "2", "3"]:
            portal = portales_sugeridos[int(choice) - 1]
        else:
            portal = portales_sugeridos[0]

        article_paths, podcast_path = main_with_podcast(
            portal, analysis_limit=100, top_n=5
        )
