"""
Atualiza o token em todos os .env dos eventos.
Cole o token abaixo e rode: python atualizar_tokens.py
"""
import os

TOKEN = input("Cole o token aqui e pressione Enter:\n> ").strip()

BASE = r'C:\Users\Kauan Fernandes\Desktop\meep_eventos'

atualizados = 0
for pasta in os.listdir(BASE):
    env_path = os.path.join(BASE, pasta, '.env')
    if not os.path.exists(env_path):
        continue
    with open(env_path, 'r') as f:
        conteudo = f.read()
    novo = '\n'.join(
        f'MEEP_TOKEN={TOKEN}' if linha.startswith('MEEP_TOKEN=') else linha
        for linha in conteudo.splitlines()
    )
    with open(env_path, 'w') as f:
        f.write(novo)
    atualizados += 1
    print(f'  OK: {pasta}/.env')

print(f'\nToken atualizado em {atualizados} pastas.')
