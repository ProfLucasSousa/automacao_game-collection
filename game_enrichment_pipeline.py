"""
Pipeline para enriquecer JSON de jogos com trailers do YouTube e links de lojas
"""

import json
import requests
import time
from urllib.parse import quote
from typing import Dict, List, Optional


class GameEnrichmentPipeline:
    def __init__(self, youtube_api_key: Optional[str] = None):
        """
        Inicializa o pipeline
        
        Args:
            youtube_api_key: Chave da API do YouTube (opcional, usa busca HTML se não fornecida)
        """
        self.youtube_api_key = youtube_api_key
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
    def search_youtube_trailer(self, game_name: str, year: int) -> str:
        """
        Busca trailer oficial no YouTube com fallback para PT-BR
        
        Args:
            game_name: Nome do jogo
            year: Ano de lançamento
            
        Returns:
            URL do YouTube ou string vazia
        """
        search_queries = [
            f"{game_name} official trailer",
            f"{game_name} trailer oficial",
            f"{game_name} {year} official trailer",
            f"{game_name} {year} trailer",
            f"{game_name} gameplay trailer",
            f"{game_name} trailer pt-br"
        ]
        
        for query in search_queries:
            video_id = self._search_youtube_video(query)
            if video_id:
                return f"https://www.youtube.com/watch?v={video_id}"
                
        return ""
    
    def _search_youtube_video(self, query: str) -> Optional[str]:
        """
        Busca vídeo no YouTube usando API ou scraping
        
        Args:
            query: Query de busca
            
        Returns:
            ID do vídeo ou None
        """
        if self.youtube_api_key:
            return self._search_youtube_api(query)
        else:
            return self._search_youtube_scraping(query)
    
    def _search_youtube_api(self, query: str) -> Optional[str]:
        """
        Busca usando YouTube Data API v3
        
        Args:
            query: Query de busca
            
        Returns:
            ID do vídeo ou None
        """
        try:
            url = "https://www.googleapis.com/youtube/v3/search"
            params = {
                'part': 'snippet',
                'q': query,
                'type': 'video',
                'maxResults': 1,
                'key': self.youtube_api_key,
                'videoDuration': 'any',
                'order': 'relevance'
            }
            
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            if data.get('items'):
                return data['items'][0]['id']['videoId']
                
        except Exception as e:
            print(f"Erro na busca API do YouTube para '{query}': {e}")
            
        return None
    
    def _search_youtube_scraping(self, query: str) -> Optional[str]:
        """
        Busca usando scraping simples do YouTube
        
        Args:
            query: Query de busca
            
        Returns:
            ID do vídeo ou None
        """
        try:
            # Busca na página de resultados do YouTube
            search_url = f"https://www.youtube.com/results?search_query={quote(query)}"
            response = self.session.get(search_url, timeout=10)
            response.raise_for_status()
            
            # Procura por padrão de ID de vídeo
            import re
            pattern = r'"videoId":"([a-zA-Z0-9_-]{11})"'
            matches = re.findall(pattern, response.text)
            
            if matches:
                return matches[0]
                
        except Exception as e:
            print(f"Erro no scraping do YouTube para '{query}': {e}")
            
        return None
    
    def search_store_links(self, game_name: str, year: int, source: str) -> Dict[str, str]:
        """
        Busca links das lojas por plataforma
        
        Args:
            game_name: Nome do jogo
            year: Ano de lançamento
            source: Fonte original (Amazon, Steam, etc.)
            
        Returns:
            Dicionário com links das lojas
        """
        store_links = {}
        
        # Steam
        steam_link = self._search_steam(game_name)
        if steam_link:
            store_links['Steam'] = steam_link
        
        # Epic Games Store
        epic_link = self._search_epic(game_name)
        if epic_link:
            store_links['Epic'] = epic_link
        
        # GOG
        gog_link = self._search_gog(game_name)
        if gog_link:
            store_links['GOG'] = gog_link
        
        # Mantém a fonte original se não encontrou nada
        if not store_links and source:
            # Se source for uma lista, usa o primeiro item
            if isinstance(source, list) and len(source) > 0:
                store_links[source[0]] = ""
            elif isinstance(source, str):
                store_links[source] = ""
            
        return store_links
    
    def _search_steam(self, game_name: str) -> Optional[str]:
        """
        Busca jogo na Steam
        
        Args:
            game_name: Nome do jogo
            
        Returns:
            URL da Steam ou None
        """
        try:
            # Busca usando a API de busca da Steam
            search_url = "https://store.steampowered.com/api/storesearch/"
            params = {
                'term': game_name,
                'l': 'english',
                'cc': 'US'
            }
            
            response = self.session.get(search_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            if data.get('items') and len(data['items']) > 0:
                app_id = data['items'][0]['id']
                return f"https://store.steampowered.com/app/{app_id}/"
                
        except Exception as e:
            print(f"Erro na busca Steam para '{game_name}': {e}")
            
        return None
    
    def _search_epic(self, game_name: str) -> Optional[str]:
        """
        Busca jogo na Epic Games Store
        
        Args:
            game_name: Nome do jogo
            
        Returns:
            URL da Epic ou None
        """
        try:
            # A Epic não tem API pública, então usa busca por slug
            slug = game_name.lower().replace(' ', '-').replace("'", '').replace(':', '')
            slug = ''.join(c for c in slug if c.isalnum() or c == '-')
            
            # Tenta acessar a página do jogo
            epic_url = f"https://store.epicgames.com/en-US/p/{slug}"
            response = self.session.head(epic_url, timeout=10, allow_redirects=True)
            
            if response.status_code == 200:
                return epic_url
                
        except Exception as e:
            print(f"Erro na busca Epic para '{game_name}': {e}")
            
        return None
    
    def _search_gog(self, game_name: str) -> Optional[str]:
        """
        Busca jogo no GOG
        
        Args:
            game_name: Nome do jogo
            
        Returns:
            URL do GOG ou None
        """
        try:
            # GOG possui API de busca
            search_url = "https://embed.gog.com/games/ajax/filtered"
            params = {
                'mediaType': 'game',
                'search': game_name
            }
            
            response = self.session.get(search_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            if data.get('products') and len(data['products']) > 0:
                slug = data['products'][0]['slug']
                return f"https://www.gog.com/game/{slug}"
                
        except Exception as e:
            print(f"Erro na busca GOG para '{game_name}': {e}")
            
        return None
    
    def enrich_game(self, game: Dict) -> Dict:
        """
        Enriquece um jogo com trailer e links de lojas
        
        Args:
            game: Dicionário com dados do jogo
            
        Returns:
            Dicionário enriquecido
        """
        print(f"Processando: {game['Name']}")
        
        # Busca trailer se não existir
        if not game.get('TrailerYoutube'):
            trailer = self.search_youtube_trailer(game['Name'], game.get('ReleaseYear', 2020))
            game['TrailerYoutube'] = trailer
            if trailer:
                print(f"  ✓ Trailer encontrado: {trailer}")
            else:
                print(f"  ✗ Trailer não encontrado")
        
        # Busca links de lojas
        store_links = self.search_store_links(
            game['Name'],
            game.get('ReleaseYear', 2020),
            game.get('Source', '')
        )
        
        if store_links:
            # Merge com links existentes
            existing_links = game.get('StoreLinks', {})
            game['StoreLinks'] = {**existing_links, **store_links}
            print(f"  ✓ Links encontrados: {', '.join(store_links.keys())}")
        else:
            print(f"  ✗ Links de loja não encontrados")
        
        # Pequeno delay para não sobrecarregar APIs
        time.sleep(0.5)
        
        return game
    
    def process_json(self, input_path: str, output_path: str, limit: Optional[int] = None):
        """
        Processa arquivo JSON completo
        
        Args:
            input_path: Caminho do arquivo de entrada
            output_path: Caminho do arquivo de saída
            limit: Limite de jogos a processar (None = todos)
        """
        print(f"Lendo arquivo: {input_path}")
        
        # Lê JSON
        with open(input_path, 'r', encoding='utf-8') as f:
            games = json.load(f)
        
        total = len(games)
        if limit:
            games = games[:limit]
            print(f"Processando {len(games)} de {total} jogos (limite aplicado)")
        else:
            print(f"Processando {total} jogos")
        
        # Processa cada jogo
        enriched_games = []
        save_interval = 50  # Salva a cada 50 jogos
        
        for i, game in enumerate(games, 1):
            print(f"\n[{i}/{len(games)}]", end=" ")
            enriched_game = self.enrich_game(game)
            enriched_games.append(enriched_game)
            
            # Salva progressivamente a cada save_interval jogos
            if i % save_interval == 0:
                print(f"\n💾 Salvando progresso ({i}/{len(games)} jogos)...")
                with open(output_path, 'w', encoding='utf-8') as f:
                    json.dump(enriched_games, f, ensure_ascii=False, indent=2)
                print(f"✓ Progresso salvo!")
        
        # Salva resultado
        print(f"\n\nSalvando arquivo enriquecido: {output_path}")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(enriched_games, f, ensure_ascii=False, indent=2)
        
        print(f"✓ Processo concluído! {len(enriched_games)} jogos processados.")


def main():
    """
    Função principal
    """
    import os
    import sys
    
    # Tenta carregar .env se existir
    env_file = os.path.join(os.path.dirname(__file__), '.env')
    if os.path.exists(env_file):
        print(f"📄 Carregando variáveis de ambiente de: {env_file}")
        try:
            # Tenta usar python-dotenv se disponível
            from dotenv import load_dotenv
            load_dotenv(env_file)
            print("✓ Variáveis carregadas\n")
        except ImportError:
            # Se não tiver dotenv, lê manualmente
            with open(env_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        os.environ[key.strip()] = value.strip()
            print("✓ Variáveis carregadas\n")
    
    # Tenta carregar configuração de arquivo
    config_file = os.path.join(os.path.dirname(__file__), 'pipeline_config.json')
    config = {}
    
    if os.path.exists(config_file):
        print(f"📄 Carregando configuração de: {config_file}")
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
            print("✓ Configuração carregada\n")
        except Exception as e:
            print(f"⚠ Erro ao carregar configuração: {e}")
            print("→ Usando configuração padrão\n")
    
    # Configurações (prioridade: config file > variáveis de ambiente > padrão)
    INPUT_FILE = config.get('input_file', r"c:\Users\Lucas\Downloads\games_round1_v2.json")
    OUTPUT_FILE = config.get('output_file', r"c:\Users\Lucas\Downloads\games_round1_v2_enriched.json")
    
    # API Key do YouTube (opcional - deixe None para usar scraping)
    # Obtenha em: https://console.cloud.google.com/apis/credentials
    YOUTUBE_API_KEY = config.get('youtube_api_key') or os.environ.get('YOUTUBE_API_KEY', None)
    
    if YOUTUBE_API_KEY:
        print("✓ YouTube API Key configurada")
    else:
        print("ℹ YouTube API Key não configurada - usando scraping")
        print("  (Para melhores resultados, configure uma API Key)")
    
    # Limite de jogos para teste (None = todos)
    LIMIT = config.get('limit', None)  # Mude para 10 para testar com poucos jogos
    
    print()
    
    # Verifica se arquivo de entrada existe
    if not os.path.exists(INPUT_FILE):
        print(f"❌ ERRO: Arquivo de entrada não encontrado!")
        print(f"   {INPUT_FILE}")
        print(f"\nVerifique o caminho ou execute:")
        print(f"   python setup_pipeline.py")
        sys.exit(1)
    
    # Cria pipeline
    pipeline = GameEnrichmentPipeline(youtube_api_key=YOUTUBE_API_KEY)
    
    # Processa
    try:
        pipeline.process_json(INPUT_FILE, OUTPUT_FILE, limit=LIMIT)
        
        # Sugere análise dos resultados
        print(f"\n💡 Para ver estatísticas detalhadas, execute:")
        print(f"   python analyze_results.py")
        
    except KeyboardInterrupt:
        print(f"\n\n⚠ Processo interrompido pelo usuário")
        print(f"→ Progresso parcial pode ter sido salvo em: {OUTPUT_FILE}")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ ERRO: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
