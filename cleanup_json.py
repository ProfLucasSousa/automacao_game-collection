"""
Script para remover chaves DescriptionOriginal e DescriptionOriginalLang do JSON
"""
import json

# Lê o arquivo
print("Lendo arquivo...")
with open('games_round1_v2_translated.json', 'r', encoding='utf-8') as f:
    games = json.load(f)

print(f"Total de jogos: {len(games)}")

# Remove as chaves
removed_count = 0
for game in games:
    if 'DescriptionOriginal' in game:
        del game['DescriptionOriginal']
        removed_count += 1
    if 'DescriptionOriginalLang' in game:
        del game['DescriptionOriginalLang']

print(f"Chaves removidas de {removed_count} jogos")

# Salva o arquivo
print("Salvando arquivo...")
with open('games_round1_v2_translated.json', 'w', encoding='utf-8') as f:
    json.dump(games, f, ensure_ascii=False, indent=2)

print("✓ Processo concluído!")
