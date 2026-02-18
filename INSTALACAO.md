# 🎮 Guia de Instalação Rápida

## Pré-requisitos

- Python 3.7 ou superior
- Conexão com a internet
- Windows, Linux ou macOS

## Instalação em 3 Passos

### 1️⃣ Verifique o Python

```bash
python --version
```

Se não tiver Python instalado:
- **Windows/Mac**: https://www.python.org/downloads/
- **Linux**: `sudo apt install python3 python3-pip`

### 2️⃣ Instale as Dependências

```bash
cd C:\Users\Lucas\Downloads
pip install -r requirements.txt
```

### 3️⃣ Execute!

**Windows:**
```bash
run_pipeline.bat
```

**Ou linha de comando:**
```bash
python test_pipeline.py
```

## ⚙️ Configuração (Opcional mas Recomendado)

### Obter API Key do YouTube

A API Key melhora muito os resultados e evita bloqueios.

1. Acesse: https://console.cloud.google.com/
2. Crie um projeto ou selecione existente
3. Vá em "APIs & Services" > "Library"
4. Procure "YouTube Data API v3" e clique em "Enable"
5. Vá em "Credentials" > "Create Credentials" > "API Key"
6. Copie a chave gerada

### Configurar a API Key

**Método 1 - Via Script:**
```bash
python setup_pipeline.py
```

**Método 2 - Variável de Ambiente:**
```bash
# Windows
set YOUTUBE_API_KEY=sua_chave_aqui

# Linux/Mac
export YOUTUBE_API_KEY=sua_chave_aqui
```

**Método 3 - Arquivo .env:**
Crie um arquivo `.env` na pasta do projeto:
```
YOUTUBE_API_KEY=sua_chave_aqui
```

## 🎯 Primeiro Uso

### Teste Rápido (5 jogos)

```bash
python test_pipeline.py
```

Isso vai:
- ✅ Processar apenas 5 jogos
- ✅ Criar `games_test_output.json`
- ✅ Mostrar se está funcionando

### Análise dos Resultados

```bash
python analyze_results.py games_test_output.json
```

Mostra estatísticas completas dos jogos processados.

### Execução Completa

Se o teste funcionou bem:

```bash
python game_enrichment_pipeline.py
```

Isso vai processar TODOS os jogos do arquivo original.

## 📊 Resultados

Após a execução, você terá:
- `games_round1_v2_enriched.json` - Arquivo enriquecido
- Estatísticas no terminal
- Todos os campos preenchidos:
  - `TrailerYoutube`: Link do YouTube
  - `StoreLinks`: Links das lojas (Steam, Epic, GOG)

## 🆘 Solução de Problemas

### "Python não encontrado"
- Instale Python 3.7+
- No Windows, marque "Add Python to PATH" durante a instalação

### "ModuleNotFoundError: requests"
```bash
pip install requests
```

### "Poucos resultados encontrados"
- Configure a API Key do YouTube
- Alguns jogos antigos podem não ter trailer oficial

### "ConnectionError"
- Verifique sua conexão com a internet
- Aguarde alguns minutos se foi temporariamente bloqueado

### Scraping bloqueado pelo YouTube
- Use a API Key (recomendado)
- Reduza o limite de jogos processados por vez
- Aumente o delay no código (linha do `time.sleep`)

## 💡 Dicas

1. **Sempre teste primeiro** com poucos jogos
2. **Use a API Key** para melhores resultados
3. **Monitore o progresso** no terminal
4. **Analise os resultados** com `analyze_results.py`
5. **Faça backup** do arquivo original antes de processar

## 📞 Suporte

Se tiver problemas:
1. Verifique se seguiu todos os passos
2. Confirme que as dependências estão instaladas
3. Teste com poucos jogos primeiro
4. Verifique os logs no terminal

## 🚀 Próximos Passos

Após enriquecer o JSON:
- Analise as estatísticas
- Verifique manualmente alguns jogos
- Use o JSON enriquecido em sua aplicação
- Faça processamento adicional se necessário
