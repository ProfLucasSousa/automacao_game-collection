"""
Script de configuração interativo para o pipeline
"""

import os
import json


def setup_youtube_api():
    """Configura a API Key do YouTube"""
    print("\n" + "=" * 60)
    print("CONFIGURAÇÃO DA API DO YOUTUBE")
    print("=" * 60)
    
    print("\nO pipeline pode funcionar de duas formas:")
    print("1. SEM API Key - Usa scraping (mais lento, pode ser bloqueado)")
    print("2. COM API Key - Usa YouTube Data API v3 (recomendado)")
    
    choice = input("\nDeseja configurar uma API Key? (s/n): ").lower()
    
    if choice == 's':
        print("\nPara obter uma API Key do YouTube:")
        print("1. Acesse: https://console.cloud.google.com/")
        print("2. Crie um projeto ou selecione um existente")
        print("3. Vá em 'APIs & Services' > 'Credentials'")
        print("4. Clique em 'Create Credentials' > 'API Key'")
        print("5. Ative a 'YouTube Data API v3' no projeto")
        
        api_key = input("\nCole sua API Key aqui: ").strip()
        
        if api_key:
            # Salva em arquivo .env
            env_path = os.path.join(os.path.dirname(__file__), '.env')
            with open(env_path, 'w') as f:
                f.write(f"YOUTUBE_API_KEY={api_key}\n")
            
            print(f"\n✓ API Key salva em: {env_path}")
            print("  O pipeline usará esta chave automaticamente")
            
            # Também define na sessão atual
            os.environ['YOUTUBE_API_KEY'] = api_key
        else:
            print("\n✗ Nenhuma chave fornecida. O pipeline usará scraping.")
    else:
        print("\n→ O pipeline usará scraping (sem API Key)")


def configure_paths():
    """Configura os caminhos de entrada e saída"""
    print("\n" + "=" * 60)
    print("CONFIGURAÇÃO DE ARQUIVOS")
    print("=" * 60)
    
    default_input = r"c:\Users\Lucas\Downloads\games_round1_v2.json"
    default_output = r"c:\Users\Lucas\Downloads\games_round1_v2_enriched.json"
    
    print(f"\nArquivo de entrada padrão:")
    print(f"  {default_input}")
    
    custom_input = input("\nUsar outro arquivo? (Enter para padrão, ou digite o caminho): ").strip()
    input_file = custom_input if custom_input else default_input
    
    print(f"\nArquivo de saída padrão:")
    print(f"  {default_output}")
    
    custom_output = input("\nUsar outro arquivo? (Enter para padrão, ou digite o caminho): ").strip()
    output_file = custom_output if custom_output else default_output
    
    # Verifica se arquivo de entrada existe
    if not os.path.exists(input_file):
        print(f"\n⚠ AVISO: Arquivo de entrada não encontrado!")
        print(f"  {input_file}")
        print(f"  Verifique o caminho e tente novamente.")
        return None
    
    return {
        'input': input_file,
        'output': output_file
    }


def configure_limit():
    """Configura limite de jogos a processar"""
    print("\n" + "=" * 60)
    print("QUANTIDADE DE JOGOS")
    print("=" * 60)
    
    print("\nQuantos jogos deseja processar?")
    print("  - Digite um número para testar com poucos jogos")
    print("  - Digite 0 ou Enter para processar todos")
    
    limit_input = input("\nQuantidade (Enter = todos): ").strip()
    
    if limit_input and limit_input.isdigit() and int(limit_input) > 0:
        limit = int(limit_input)
        print(f"\n→ Processará {limit} jogos")
        return limit
    else:
        print("\n→ Processará todos os jogos")
        return None


def save_config(config: dict):
    """Salva configuração em arquivo JSON"""
    config_path = os.path.join(os.path.dirname(__file__), 'pipeline_config.json')
    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2)
    print(f"\n✓ Configuração salva em: {config_path}")


def main():
    """Função principal de configuração"""
    print("\n" + "=" * 60)
    print("BEM-VINDO AO PIPELINE DE ENRIQUECIMENTO DE JOGOS")
    print("=" * 60)
    
    # Configurações
    setup_youtube_api()
    
    paths = configure_paths()
    if not paths:
        print("\n✗ Configuração cancelada.")
        return
    
    limit = configure_limit()
    
    # Salva configuração
    config = {
        'input_file': paths['input'],
        'output_file': paths['output'],
        'limit': limit
    }
    save_config(config)
    
    # Pergunta se quer executar agora
    print("\n" + "=" * 60)
    print("CONFIGURAÇÃO CONCLUÍDA")
    print("=" * 60)
    
    run_now = input("\nDeseja executar o pipeline agora? (s/n): ").lower()
    
    if run_now == 's':
        print("\n→ Executando pipeline...\n")
        from game_enrichment_pipeline import GameEnrichmentPipeline
        
        api_key = os.environ.get('YOUTUBE_API_KEY')
        pipeline = GameEnrichmentPipeline(youtube_api_key=api_key)
        pipeline.process_json(config['input_file'], config['output_file'], config['limit'])
    else:
        print("\n→ Para executar depois, use:")
        print("    python game_enrichment_pipeline.py")
        print("\n  Ou para teste rápido:")
        print("    python test_pipeline.py")


if __name__ == "__main__":
    main()
