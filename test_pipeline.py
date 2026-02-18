"""
Script de teste rápido - processa apenas os primeiros 5 jogos
"""

from game_enrichment_pipeline import GameEnrichmentPipeline

def test_pipeline():
    """Testa o pipeline com poucos jogos"""
    
    INPUT_FILE = r"c:\Users\Lucas\Downloads\games_round1_v2.json"
    OUTPUT_FILE = r"c:\Users\Lucas\Downloads\games_test_output.json"
    
    print("=" * 60)
    print("TESTE DO PIPELINE - 5 JOGOS")
    print("=" * 60)
    
    # Cria pipeline sem API key (usa scraping)
    pipeline = GameEnrichmentPipeline(youtube_api_key=None)
    
    # Processa apenas 5 jogos
    pipeline.process_json(INPUT_FILE, OUTPUT_FILE, limit=5)
    
    print("\n" + "=" * 60)
    print("TESTE CONCLUÍDO!")
    print("=" * 60)
    print(f"\nArquivo salvo em: {OUTPUT_FILE}")
    print("\nSe os resultados parecem bons, execute o script completo:")
    print("  python game_enrichment_pipeline.py")


if __name__ == "__main__":
    test_pipeline()
