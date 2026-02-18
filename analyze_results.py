"""
Analisador de resultados do pipeline de enriquecimento
"""

import json
import sys
from typing import Dict, List


def analyze_enriched_json(file_path: str):
    """
    Analisa o JSON enriquecido e mostra estatísticas
    
    Args:
        file_path: Caminho do arquivo JSON enriquecido
    """
    print("=" * 70)
    print("ANÁLISE DO JSON ENRIQUECIDO")
    print("=" * 70)
    print(f"\nArquivo: {file_path}\n")
    
    # Lê o arquivo
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            games = json.load(f)
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {file_path}")
        return
    except json.JSONDecodeError:
        print(f"❌ Erro ao ler JSON: arquivo inválido")
        return
    
    total_games = len(games)
    
    # Estatísticas de trailers
    games_with_trailer = sum(1 for g in games if g.get('TrailerYoutube'))
    games_without_trailer = total_games - games_with_trailer
    trailer_percentage = (games_with_trailer / total_games * 100) if total_games > 0 else 0
    
    # Estatísticas de lojas
    store_counts = {}
    games_with_stores = 0
    games_without_any_store = 0
    
    for game in games:
        store_links = game.get('StoreLinks', {})
        has_any_store = False
        
        for store, link in store_links.items():
            if link:  # Link não vazio
                has_any_store = True
                store_counts[store] = store_counts.get(store, 0) + 1
        
        if has_any_store:
            games_with_stores += 1
        else:
            games_without_any_store += 1
    
    # Jogos por classificação
    classifications = {}
    for game in games:
        cls = game.get('Classification', 'Desconhecido')
        classifications[cls] = classifications.get(cls, 0) + 1
    
    # Jogos por fonte
    sources = {}
    for game in games:
        src = game.get('Source', 'Desconhecido')
        # Se source for uma lista, usa o primeiro elemento
        if isinstance(src, list):
            src = src[0] if len(src) > 0 else 'Desconhecido'
        sources[src] = sources.get(src, 0) + 1
    
    # Exibe resultados
    print("📊 RESUMO GERAL")
    print("-" * 70)
    print(f"  Total de jogos:              {total_games}")
    print()
    
    print("🎬 TRAILERS DO YOUTUBE")
    print("-" * 70)
    print(f"  Com trailer:                 {games_with_trailer} ({trailer_percentage:.1f}%)")
    print(f"  Sem trailer:                 {games_without_trailer} ({100-trailer_percentage:.1f}%)")
    print()
    
    print("🛒 LINKS DE LOJAS")
    print("-" * 70)
    print(f"  Jogos com pelo menos 1 loja: {games_with_stores}")
    print(f"  Jogos sem nenhuma loja:      {games_without_any_store}")
    print()
    print("  Por plataforma:")
    for store, count in sorted(store_counts.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / total_games * 100) if total_games > 0 else 0
        print(f"    {store:20} {count:4} jogos ({percentage:5.1f}%)")
    print()
    
    print("📂 POR CLASSIFICAÇÃO")
    print("-" * 70)
    for cls, count in sorted(classifications.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / total_games * 100) if total_games > 0 else 0
        print(f"  {cls:20} {count:4} jogos ({percentage:5.1f}%)")
    print()
    
    print("📦 POR FONTE ORIGINAL")
    print("-" * 70)
    for src, count in sorted(sources.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / total_games * 100) if total_games > 0 else 0
        print(f"  {src:20} {count:4} jogos ({percentage:5.1f}%)")
    print()
    
    # Top jogos mais completos
    print("⭐ TOP 10 JOGOS MAIS COMPLETOS")
    print("-" * 70)
    
    scored_games = []
    for game in games:
        score = 0
        if game.get('TrailerYoutube'):
            score += 10
        score += len([link for link in game.get('StoreLinks', {}).values() if link]) * 5
        scored_games.append((game['Name'], score, game))
    
    scored_games.sort(key=lambda x: x[1], reverse=True)
    
    for i, (name, score, game) in enumerate(scored_games[:10], 1):
        trailer = "✓" if game.get('TrailerYoutube') else "✗"
        stores = len([link for link in game.get('StoreLinks', {}).values() if link])
        print(f"  {i:2}. {name[:45]:45} [Trailer: {trailer}] [Lojas: {stores}]")
    print()
    
    # Jogos sem nenhum dado
    incomplete_games = [g for g in games if not g.get('TrailerYoutube') 
                       and not any(g.get('StoreLinks', {}).values())]
    
    if incomplete_games:
        print(f"⚠️  JOGOS SEM DADOS ({len(incomplete_games)})")
        print("-" * 70)
        for game in incomplete_games[:20]:
            year = game.get('ReleaseYear', '?')
            print(f"  - {game['Name']} ({year})")
        if len(incomplete_games) > 20:
            print(f"  ... e mais {len(incomplete_games) - 20} jogos")
        print()
    
    print("=" * 70)
    print("✓ ANÁLISE CONCLUÍDA")
    print("=" * 70)


def compare_files(original_file: str, enriched_file: str):
    """
    Compara arquivo original com o enriquecido
    
    Args:
        original_file: Arquivo JSON original
        enriched_file: Arquivo JSON enriquecido
    """
    print("\n" + "=" * 70)
    print("COMPARAÇÃO: ANTES vs DEPOIS")
    print("=" * 70)
    
    try:
        with open(original_file, 'r', encoding='utf-8') as f:
            original = json.load(f)
        with open(enriched_file, 'r', encoding='utf-8') as f:
            enriched = json.load(f)
    except FileNotFoundError as e:
        print(f"❌ Arquivo não encontrado: {e.filename}")
        return
    
    orig_trailers = sum(1 for g in original if g.get('TrailerYoutube'))
    enrich_trailers = sum(1 for g in enriched if g.get('TrailerYoutube'))
    
    orig_stores = {}
    for game in original:
        for store, link in game.get('StoreLinks', {}).items():
            if link:
                orig_stores[store] = orig_stores.get(store, 0) + 1
    
    enrich_stores = {}
    for game in enriched:
        for store, link in game.get('StoreLinks', {}).items():
            if link:
                enrich_stores[store] = enrich_stores.get(store, 0) + 1
    
    print("\n📈 TRAILERS ADICIONADOS")
    print("-" * 70)
    print(f"  Antes:  {orig_trailers}")
    print(f"  Depois: {enrich_trailers}")
    print(f"  Ganho:  +{enrich_trailers - orig_trailers}")
    
    print("\n📈 LINKS DE LOJAS ADICIONADOS")
    print("-" * 70)
    all_stores = set(list(orig_stores.keys()) + list(enrich_stores.keys()))
    for store in sorted(all_stores):
        before = orig_stores.get(store, 0)
        after = enrich_stores.get(store, 0)
        gain = after - before
        print(f"  {store:20} {before:4} → {after:4} (+{gain})")
    
    print("\n" + "=" * 70)


def main():
    """Função principal"""
    if len(sys.argv) < 2:
        # Usa arquivo padrão
        file_path = r"c:\Users\Lucas\Downloads\games_round1_v2_enriched.json"
        analyze_enriched_json(file_path)
        
        # Tenta comparar com original
        original_path = r"c:\Users\Lucas\Downloads\games_round1_v2.json"
        compare_files(original_path, file_path)
    elif len(sys.argv) == 2:
        analyze_enriched_json(sys.argv[1])
    else:
        compare_files(sys.argv[1], sys.argv[2])


if __name__ == "__main__":
    main()
