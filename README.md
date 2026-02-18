# 🎮 Automação Game Collection

Sistema completo de automação para enriquecimento e tradução de coleções de jogos em formato JSON. Este projeto oferece pipelines para buscar trailers, links de lojas e traduzir descrições automaticamente.

## 📋 Índice

- [Visão Geral](#-visão-geral)
- [Funcionalidades](#-funcionalidades)
- [Início Rápido](#-início-rápido)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Pipelines Disponíveis](#-pipelines-disponíveis)
- [Scripts Auxiliares](#-scripts-auxiliares)
- [Configuração](#-configuração)
- [Uso Detalhado](#-uso-detalhado)
- [Exemplos](#-exemplos)
- [Troubleshooting](#-troubleshooting)

## 🎯 Visão Geral

Este projeto consiste em dois pipelines principais que processam arquivos JSON contendo informações sobre jogos:

1. **Pipeline de Enriquecimento**: Adiciona trailers do YouTube e links de lojas digitais (Steam, Epic Games, GOG)
2. **Pipeline de Tradução**: Traduz descrições de jogos para português brasileiro

Ideal para quem mantém catálogos de jogos e precisa automatizar a coleta de informações complementares.

## ✨ Funcionalidades

### Pipeline de Enriquecimento
- 🎬 **Busca de Trailers no YouTube**
  - Suporte a YouTube Data API v3 (recomendado)
  - Fallback para web scraping
  - Múltiplas estratégias de busca (oficial, PT-BR, gameplay)
  - Busca inteligente com ano e variações do nome

- 🛒 **Busca de Links de Lojas**
  - **Steam**: API oficial de busca
  - **Epic Games Store**: Busca por slug
  - **GOG**: API de pesquisa
  - Validação automática de URLs

- ⚡ **Processamento Inteligente**
  - Rate limiting entre requisições
  - Tratamento robusto de erros
  - Logging detalhado do progresso
  - Modo de teste com limite de jogos
  - Configuração via JSON

### Pipeline de Tradução
- 🌐 **Tradução Automática**
  - Tradução de descrições para português
  - Detecção automática de idioma
  - Preserva descrições já em português
  - Suporte a múltiplas bibliotecas (deep-translator, googletrans)
  - Retry automático em caso de falha

- 📊 **Estatísticas**
  - Total de jogos processados
  - Quantidade traduzida vs já em português
  - Relatório de erros

## 🚀 Início Rápido

### Pré-requisitos
- Python 3.7 ou superior
- Conexão com internet
- Windows, Linux ou macOS

### Instalação Rápida

```bash
# Clone ou baixe o projeto
cd automacao_game-collection

# Instale as dependências
pip install -r requirements.txt
```

### Uso Básico

**Windows (Menu Interativo):**
```bash
run_pipeline.bat
```

**Linha de Comando:**
```bash
# Teste rápido com 5 jogos
python test_pipeline.py

# Pipeline completo de enriquecimento
python game_enrichment_pipeline.py

# Pipeline de tradução
python game_translation_pipeline.py
```

## 📁 Estrutura do Projeto

```
automacao_game-collection/
│
├── 📄 README.md                          # Este arquivo
├── 📄 INSTALACAO.md                      # Guia detalhado de instalação
├── 📄 requirements.txt                   # Dependências Python
│
├── 🔧 Pipelines Principais
│   ├── game_enrichment_pipeline.py       # Pipeline de enriquecimento
│   └── game_translation_pipeline.py      # Pipeline de tradução
│
├── 🛠️ Scripts Auxiliares
│   ├── setup_pipeline.py                 # Configurador interativo
│   ├── test_pipeline.py                  # Teste com poucos jogos
│   ├── analyze_results.py                # Análise de resultados
│   ├── cleanup_json.py                   # Limpeza de campos extras
│   └── run_pipeline.bat                  # Menu Windows
│
├── ⚙️ Arquivos de Configuração
│   ├── pipeline_config.json              # Configuração do enriquecimento
│   ├── pipeline_config.example.json      # Exemplo de configuração
│   └── translation_config.json           # Configuração da tradução
│
└── 📊 Arquivos de Dados (gerados)
    ├── games_round1_v2_enriched.json     # Jogos enriquecidos
    └── games_round1_v2_translated.json   # Jogos traduzidos
```

## 🔄 Pipelines Disponíveis

### 1. Pipeline de Enriquecimento

**Arquivo:** `game_enrichment_pipeline.py`

Adiciona trailers e links de lojas aos jogos.

**Recursos:**
- Busca trailers no YouTube com múltiplas estratégias
- Pesquisa em Steam, Epic Games e GOG
- Configuração flexível via JSON
- Filtros por classificação, fonte, ano
- Modo incremental (skip se já tem dados)

**Uso:**
```bash
# Modo básico (sem API Key)
python game_enrichment_pipeline.py

# Com API Key do YouTube
set YOUTUBE_API_KEY=sua_chave_aqui
python game_enrichment_pipeline.py

# Apenas alguns jogos
python game_enrichment_pipeline.py --limit 10
```

**Entrada:**
```json
{
  "Name": "The Witcher 3",
  "ReleaseYear": 2015,
  "TrailerYoutube": "",
  "StoreLinks": {}
}
```

**Saída:**
```json
{
  "Name": "The Witcher 3",
  "ReleaseYear": 2015,
  "TrailerYoutube": "https://www.youtube.com/watch?v=c0i88t0Kacs",
  "StoreLinks": {
    "Steam": "https://store.steampowered.com/app/292030/",
    "GOG": "https://www.gog.com/game/the_witcher_3_wild_hunt",
    "Epic": "https://store.epicgames.com/en-US/p/the-witcher-3-wild-hunt"
  }
}
```

### 2. Pipeline de Tradução

**Arquivo:** `game_translation_pipeline.py`

Traduz descrições de jogos para português.

**Recursos:**
- Detecção automática de idioma
- Preserva textos já em português
- Suporte a deep-translator e googletrans
- Retry automático
- Estatísticas detalhadas

**Uso:**
```bash
python game_translation_pipeline.py
```

**Entrada:**
```json
{
  "Name": "Cyberpunk 2077",
  "Description": "An open-world, action-adventure story set in Night City..."
}
```

**Saída:**
```json
{
  "Name": "Cyberpunk 2077",
  "Description": "Uma história de ação e aventura em mundo aberto situada em Night City..."
}
```

## 🛠️ Scripts Auxiliares

### setup_pipeline.py
Configurador interativo para o pipeline.

```bash
python setup_pipeline.py
```

**Funcionalidades:**
- Configuração da API Key do YouTube
- Definição de arquivos de entrada/saída
- Escolha de quantidade de jogos
- Criação de arquivo `.env`

### test_pipeline.py
Teste rápido com apenas 5 jogos.

```bash
python test_pipeline.py
```

**Uso recomendado:**
1. Execute primeiro para testar configuração
2. Verifique o arquivo de saída
3. Se OK, execute o pipeline completo

### analyze_results.py
Análise estatística dos resultados.

```bash
# Análise de um arquivo
python analyze_results.py games_round1_v2_enriched.json

# Comparação entre dois arquivos
python analyze_results.py original.json enriquecido.json
```

**Mostra:**
- Total de jogos processados
- Taxa de sucesso em trailers
- Distribuição por loja
- Jogos por classificação
- Jogos por fonte
- Top jogos mais completos

### cleanup_json.py
Remove campos temporários do JSON.

```bash
python cleanup_json.py
```

Remove campos como `DescriptionOriginal` e `DescriptionOriginalLang`.

### run_pipeline.bat
Menu interativo para Windows.

```bash
run_pipeline.bat
```

**Opções:**
1. Configurar pipeline
2. Teste rápido
3. Pipeline completo
4. Análise de resultados
5. Sair

## ⚙️ Configuração

### API Key do YouTube (Recomendado)

A API Key melhora significativamente os resultados e evita bloqueios.

**1. Obter API Key:**
1. Acesse [Google Cloud Console](https://console.cloud.google.com/)
2. Crie um projeto
3. Ative a "YouTube Data API v3"
4. Crie credenciais → API Key
5. Copie a chave

**2. Configurar:**

**Opção 1 - Via Script:**
```bash
python setup_pipeline.py
```

**Opção 2 - Variável de Ambiente:**
```bash
# Windows
set YOUTUBE_API_KEY=sua_chave_aqui

# Linux/Mac
export YOUTUBE_API_KEY=sua_chave_aqui
```

**Opção 3 - Arquivo .env:**
```bash
echo YOUTUBE_API_KEY=sua_chave_aqui > .env
```

### Arquivo pipeline_config.json

Configuração completa do pipeline de enriquecimento:

```json
{
  "input_file": "games_round1_v2.json",
  "output_file": "games_round1_v2_enriched.json",
  "limit": null,
  "youtube_api_key": "",
  "settings": {
    "delay_between_games": 0.5,
    "timeout": 10,
    "retry_attempts": 2,
    "youtube_search_queries": [
      "{name} official trailer",
      "{name} trailer oficial",
      "{name} {year} official trailer"
    ],
    "stores_to_search": ["Steam", "Epic", "GOG"]
  },
  "filters": {
    "skip_if_has_trailer": false,
    "skip_if_has_stores": false,
    "only_classification": [],
    "min_year": null,
    "max_year": null
  }
}
```

## 📖 Uso Detalhado

### Fluxo de Trabalho Recomendado

**1. Primeira Execução:**
```bash
python setup_pipeline.py
```
- Configure a API Key do YouTube
- Defina arquivos de entrada/saída
- Ajuste preferências

**2. Teste Inicial:**
```bash
python test_pipeline.py
```
- Processa apenas 5 jogos
- Valida configuração
- Verifica qualidade dos resultados

**3. Análise do Teste:**
```bash
python analyze_results.py games_test_output.json
```
- Veja estatísticas
- Identifique problemas
- Ajuste configurações se necessário

**4. Processamento Completo:**
```bash
python game_enrichment_pipeline.py
```
- Processa todos os jogos
- Gera arquivo enriquecido completo

**5. Tradução (Opcional):**
```bash
python game_translation_pipeline.py
```
- Traduz descrições para português
- Mantém originais já em português

**6. Limpeza (Opcional):**
```bash
python cleanup_json.py
```
- Remove campos temporários
- Limpa JSON final

**7. Análise Final:**
```bash
python analyze_results.py games_round1_v2_enriched.json
```
- Estatísticas completas
- Taxa de sucesso
- Relatório final

### Estratégias de Busca

#### Trailers do YouTube

O pipeline utiliza múltiplas estratégias de busca em ordem de prioridade:

1. `{nome} official trailer` - Trailer oficial em inglês
2. `{nome} trailer oficial` - Trailer oficial em português
3. `{nome} {ano} official trailer` - Com ano de lançamento
4. `{nome} {ano} trailer` - Variação com ano
5. `{nome} gameplay trailer` - Trailer de gameplay
6. `{nome} trailer pt-br` - Especificamente PT-BR

#### Links de Lojas

- **Steam:** API oficial de busca por nome
  - Validação do AppID
  - Verificação de disponibilidade
  
- **Epic Games Store:** Busca por slug gerado do nome
  - Normalização do nome
  - Verificação HTTP da URL
  
- **GOG:** API embutida de pesquisa
  - Busca por nome exato
  - Fallback para busca parcial

## 💡 Exemplos

### Exemplo 1: Enriquecimento Básico

**Entrada** (`games_input.json`):
```json
[
  {
    "Name": "Celeste",
    "ReleaseYear": 2018,
    "Classification": "Indie",
    "Source": "Amazon",
    "TrailerYoutube": "",
    "StoreLinks": {}
  }
]
```

**Comando:**
```bash
python game_enrichment_pipeline.py
```

**Saída** (`games_output.json`):
```json
[
  {
    "Name": "Celeste",
    "ReleaseYear": 2018,
    "Classification": "Indie",
    "Source": "Amazon",
    "TrailerYoutube": "https://www.youtube.com/watch?v=70d9irlxiB4",
    "StoreLinks": {
      "Steam": "https://store.steampowered.com/app/504230/",
      "Epic": "https://store.epicgames.com/en-US/p/celeste",
      "GOG": "https://www.gog.com/game/celeste"
    }
  }
]
```

### Exemplo 2: Tradução de Descrições

**Entrada:**
```json
{
  "Name": "Hades",
  "Description": "Defy the god of the dead as you hack and slash out of the Underworld in this rogue-like dungeon crawler."
}
```

**Saída:**
```json
{
  "Name": "Hades",
  "Description": "Desafie o deus dos mortos enquanto você luta para sair do Submundo neste dungeon crawler rogue-like."
}
```

### Exemplo 3: Análise de Resultados

**Comando:**
```bash
python analyze_results.py games_enriched.json
```

**Saída:**
```
======================================================================
ANÁLISE DO JSON ENRIQUECIDO
======================================================================

Arquivo: games_enriched.json

📊 RESUMO GERAL
----------------------------------------------------------------------
  Total de jogos:              150

🎬 TRAILERS DO YOUTUBE
----------------------------------------------------------------------
  Com trailer:                 142 (94.7%)
  Sem trailer:                 8 (5.3%)

🛒 LINKS DE LOJAS
----------------------------------------------------------------------
  Jogos com pelo menos 1 loja: 145
  Jogos sem nenhuma loja:      5

  Por plataforma:
    Steam                136 jogos (90.7%)
    GOG                  98 jogos (65.3%)
    Epic                 87 jogos (58.0%)

📂 POR CLASSIFICAÇÃO
----------------------------------------------------------------------
    Indie                      65 jogos (43.3%)
    AAA                        48 jogos (32.0%)
    AA                         37 jogos (24.7%)
```

## 🔧 Troubleshooting

### Problemas Comuns

#### ❌ Erro: "No module named 'requests'"

**Solução:**
```bash
pip install -r requirements.txt
```

#### ❌ Poucos trailers encontrados

**Causas:**
- Sem API Key do YouTube
- Bloqueio temporário por scraping

**Solução:**
1. Configure a API Key do YouTube
2. Aumente o delay entre requisições
3. Use modo de teste primeiro

#### ❌ Erro de conexão

**Solução:**
- Verifique conexão com internet
- Desative proxy/VPN temporariamente
- Aguarde alguns minutos se bloqueado

#### ❌ Links de Epic Games não encontrados

**Explicação:**
Epic Games não possui API pública. A busca é baseada em heurística e pode falhar para nomes complexos.

#### ❌ Tradução não funciona

**Solução:**
```bash
# Instale biblioteca de tradução
pip install deep-translator

# Ou alternativa
pip install googletrans==3.1.0a0
```

### Limitações e Quotas

| Serviço | Quota Gratuita | Recomendação |
|---------|----------------|--------------|
| YouTube Data API v3 | 10.000 unidades/dia | Use API Key |
| Steam API | Sem limite oficial | Delay de 0.5s |
| GOG API | Sem limite oficial | Delay de 0.5s |
| Epic Games | N/A (scraping) | Delay de 1s |

### Dicas de Performance

1. **Use API Key do YouTube** - Melhora taxa de sucesso em ~30%
2. **Teste primeiro** - Execute `test_pipeline.py` antes
3. **Ajuste delays** - Aumente se encontrar bloqueios
4. **Execute em horários fora de pico** - Menos chance de bloqueio
5. **Processe em lotes** - Use limite de jogos para processar aos poucos

## 📊 Estrutura de Dados

### Campos de Entrada (Mínimos)

```json
{
  "Name": "string",           // Obrigatório
  "ReleaseYear": "number",    // Recomendado para busca
  "TrailerYoutube": "string", // Será preenchido
  "StoreLinks": {}            // Será preenchido
}
```

### Campos de Saída (Enriquecidos)

```json
{
  "Name": "string",
  "ReleaseYear": "number",
  "Classification": "string",
  "Source": "string",
  "TrailerYoutube": "https://youtube.com/watch?v=...",
  "StoreLinks": {
    "Steam": "https://store.steampowered.com/app/...",
    "Epic": "https://store.epicgames.com/...",
    "GOG": "https://www.gog.com/game/..."
  }
}
```

### Campos de Tradução

```json
{
  "Description": "string",              // Descrição traduzida
  "DescriptionOriginal": "string",       // Original (removido na limpeza)
  "DescriptionOriginalLang": "string"    // Idioma detectado (removido)
}
```

## 🔄 Integração e Automação

### Executar Periodicamente (Windows)

Crie um arquivo `agendar_pipeline.bat`:

```batch
@echo off
cd C:\Users\Lucas\Downloads\automacao_game-collection
python game_enrichment_pipeline.py
python analyze_results.py games_round1_v2_enriched.json > relatorio.txt
```

Use o Agendador de Tarefas do Windows para executar periodicamente.

### Executar Periodicamente (Linux/Mac)

Adicione ao crontab:

```bash
# Executar todo domingo às 2h da manhã
0 2 * * 0 cd /path/to/automacao_game-collection && python3 game_enrichment_pipeline.py
```

## 📈 Roadmap

- [ ] Suporte a mais lojas (Humble Bundle, itch.io)
- [ ] Busca de preços
- [ ] Cache de resultados
- [ ] Interface web
- [ ] Exportação para outros formatos (CSV, Excel)
- [ ] Detecção de duplicatas
- [ ] Validação de links quebrados

## 🤝 Contribuindo

Sugestões e melhorias são bem-vindas! Este projeto foi criado para uso pessoal mas pode ser expandido.

## 📝 Licença

Uso livre para projetos pessoais e educacionais.

## 👤 Autor

Projeto desenvolvido para automação de catálogo de jogos.

---

**Última atualização:** 18 de fevereiro de 2026
