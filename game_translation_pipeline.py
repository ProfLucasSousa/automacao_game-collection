"""
Pipeline para traduzir descrições de jogos para português
"""

import json
import time
from typing import Dict, List, Optional
import re


# Importa biblioteca de tradução
try:
    from deep_translator import GoogleTranslator
    TRANSLATOR = GoogleTranslator(source='auto', target='pt')
    TRANSLATION_METHOD = 'deep_translator'
    print("✓ Usando deep_translator para tradução")
except ImportError:
    try:
        from googletrans import Translator
        TRANSLATOR = Translator()
        TRANSLATION_METHOD = 'googletrans'
        print("✓ Usando googletrans para tradução")
    except ImportError:
        print("❌ Nenhuma biblioteca de tradução encontrada!")
        print("   Instale uma das seguintes:")
        print("   pip install deep-translator")
        print("   pip install googletrans==3.1.0a0")
        TRANSLATOR = None
        TRANSLATION_METHOD = None


class GameTranslationPipeline:
    def __init__(self):
        """Inicializa o pipeline de tradução"""
        self.translator = TRANSLATOR
        self.method = TRANSLATION_METHOD
        self.stats = {
            'total': 0,
            'translated': 0,
            'already_pt': 0,
            'empty': 0,
            'errors': 0
        }
    
    def detect_language(self, text: str) -> str:
        """
        Detecta o idioma do texto
        
        Args:
            text: Texto para detectar idioma
            
        Returns:
            Código do idioma (pt, en, etc.)
        """
        if not text or len(text.strip()) < 10:
            return 'unknown'
        
        # Padrões de português
        pt_patterns = [
            r'\bde\b', r'\bdo\b', r'\bda\b', r'\bdos\b', r'\bdas\b',
            r'\bem\b', r'\bpara\b', r'\bcom\b', r'\bpor\b',
            r'\buma\b', r'\bum\b', r'\bvocê\b', r'\bsua\b', r'\bseu\b',
            r'\bção\b', r'\bções\b', r'\bção\b'
        ]
        
        # Conta quantos padrões de português existem
        pt_matches = sum(1 for pattern in pt_patterns if re.search(pattern, text.lower()))
        
        # Se tem muitos padrões de português, considera como português
        if pt_matches >= 3:
            return 'pt'
        
        # Caso contrário, tenta detectar com biblioteca
        if self.method == 'googletrans':
            try:
                detected = self.translator.detect(text[:200])
                return detected.lang
            except:
                pass
        
        return 'unknown'
    
    def translate_text(self, text: str, max_retries: int = 3) -> Optional[str]:
        """
        Traduz texto para português
        
        Args:
            text: Texto para traduzir
            max_retries: Número máximo de tentativas
            
        Returns:
            Texto traduzido ou None em caso de erro
        """
        if not text or not self.translator:
            return None
        
        # Tenta traduzir com retries
        for attempt in range(max_retries):
            try:
                if self.method == 'deep_translator':
                    # deep_translator tem limite de 5000 caracteres
                    if len(text) > 4500:
                        # Divide em partes
                        parts = []
                        current = ""
                        for sentence in text.split('. '):
                            if len(current) + len(sentence) < 4000:
                                current += sentence + '. '
                            else:
                                if current:
                                    parts.append(current)
                                current = sentence + '. '
                        if current:
                            parts.append(current)
                        
                        translated_parts = [self.translator.translate(part) for part in parts]
                        return ' '.join(translated_parts)
                    else:
                        return self.translator.translate(text)
                
                elif self.method == 'googletrans':
                    result = self.translator.translate(text, dest='pt')
                    return result.text
                
            except Exception as e:
                if attempt < max_retries - 1:
                    print(f"    ⚠ Erro na tentativa {attempt + 1}, tentando novamente...")
                    time.sleep(2)  # Aguarda antes de tentar novamente
                else:
                    print(f"    ✗ Erro ao traduzir: {e}")
                    return None
        
        return None
    
    def translate_game(self, game: Dict) -> Dict:
        """
        Traduz a descrição de um jogo se necessário
        
        Args:
            game: Dicionário com dados do jogo
            
        Returns:
            Dicionário com descrição traduzida
        """
        self.stats['total'] += 1
        
        description = game.get('Description', '')
        
        if not description or len(description.strip()) < 10:
            print(f"  ℹ Descrição vazia ou muito curta")
            self.stats['empty'] += 1
            return game
        
        # Detecta idioma
        lang = self.detect_language(description)
        
        if lang == 'pt':
            print(f"  ✓ Já em português")
            self.stats['already_pt'] += 1
            return game
        
        # Traduz
        print(f"  🌐 Detectado: {lang}, traduzindo...")
        translated = self.translate_text(description)
        
        if translated:
            # Salva descrição original
            game['DescriptionOriginal'] = description
            game['DescriptionOriginalLang'] = lang
            game['Description'] = translated
            print(f"  ✓ Traduzido com sucesso")
            self.stats['translated'] += 1
        else:
            print(f"  ✗ Falha na tradução")
            self.stats['errors'] += 1
        
        # Delay para não sobrecarregar API
        time.sleep(1)
        
        return game
    
    def process_json(self, input_path: str, output_path: str, start_index: int = 0, limit: Optional[int] = None):
        """
        Processa arquivo JSON completo
        
        Args:
            input_path: Caminho do arquivo de entrada
            output_path: Caminho do arquivo de saída
            start_index: Índice inicial (0-based)
            limit: Limite de jogos a processar (None = todos)
        """
        if not self.translator:
            print("❌ Tradutor não disponível. Instale as dependências primeiro.")
            return
        
        print(f"Lendo arquivo: {input_path}")
        
        # Lê JSON
        with open(input_path, 'r', encoding='utf-8') as f:
            games = json.load(f)
        
        total = len(games)
        
        # Aplica range
        if start_index > 0:
            games = games[start_index:]
        
        if limit:
            games = games[:limit]
            print(f"Processando {len(games)} jogos (range: {start_index} a {start_index + len(games)}) de {total} total\n")
        else:
            print(f"Processando {len(games)} jogos (de {start_index} até o final)\n")
        
        # Processa cada jogo
        translated_games = []
        save_interval = 50  # Salva a cada 50 jogos
        
        for i, game in enumerate(games, 1):
            print(f"[{i}/{len(games)}] {game['Name']}")
            translated_game = self.translate_game(game)
            translated_games.append(translated_game)
            
            # Salva progressivamente
            if i % save_interval == 0:
                print(f"\n💾 Salvando progresso ({i}/{len(games)} jogos)...")
                with open(output_path, 'w', encoding='utf-8') as f:
                    json.dump(translated_games, f, ensure_ascii=False, indent=2)
                print(f"✓ Progresso salvo!\n")
        
        # Salva resultado final
        print(f"\n\nSalvando arquivo traduzido: {output_path}")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(translated_games, f, ensure_ascii=False, indent=2)
        
        # Exibe estatísticas
        print("\n" + "="*70)
        print("📊 ESTATÍSTICAS DE TRADUÇÃO")
        print("="*70)
        print(f"  Total processado:     {self.stats['total']}")
        print(f"  ✓ Traduzidos:         {self.stats['translated']}")
        print(f"  ✓ Já em português:    {self.stats['already_pt']}")
        print(f"  ℹ Descrições vazias:  {self.stats['empty']}")
        print(f"  ✗ Erros:              {self.stats['errors']}")
        print("="*70)
        
        print(f"\n✓ Processo concluído! {len(translated_games)} jogos processados.")


def main():
    """Função principal"""
    import os
    import sys
    
    # Tenta carregar configuração
    config_file = os.path.join(os.path.dirname(__file__), 'translation_config.json')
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
    
    # Configurações
    INPUT_FILE = config.get('input_file', r"c:\Users\Lucas\Downloads\json\games_round1_v2_enriched.json")
    OUTPUT_FILE = config.get('output_file', r"c:\Users\Lucas\Downloads\json\games_round1_v2_translated.json")
    START_INDEX = config.get('start_index', 0)
    LIMIT = config.get('limit', None)  # None = todos os jogos
    
    # Verifica arquivo de entrada
    if not os.path.exists(INPUT_FILE):
        print(f"❌ ERRO: Arquivo de entrada não encontrado!")
        print(f"   {INPUT_FILE}")
        sys.exit(1)
    
    # Cria pipeline
    pipeline = GameTranslationPipeline()
    
    # Processa
    try:
        pipeline.process_json(INPUT_FILE, OUTPUT_FILE, start_index=START_INDEX, limit=LIMIT)
        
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
