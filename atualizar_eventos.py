"""
Atualiza a lista de eventos — cria pastas novas, mantém as existentes.
"""
import os, shutil
from meep_client import MeepPortalClient

client = MeepPortalClient()

# Buscar todos os locais atuais
r = client.get('Proprietario/BuscarLocaisOndeUsuarioEProprietario', params={'page': 0, 'pageSize': 100})
locais = r if isinstance(r, list) else r.get('data', [])
print(f'Total de locais no portal: {len(locais)}\n')

BASE = r'C:\Users\Kauan Fernandes\Desktop\meep_eventos'
CORE = os.path.join(BASE, 'core')

# Ler token atual do .env
env_path = r'C:\Users\Kauan Fernandes\Desktop\teste claude\meep_automation\.env'
token = ''
with open(env_path) as f:
    for linha in f:
        if linha.startswith('MEEP_TOKEN='):
            token = linha.replace('MEEP_TOKEN=', '').strip()

# Template do operacoes.py
TEMPLATE_OPERACOES = '''"""
============================================================
  OPERACOES DO CARDAPIO - {nome}
  Edite as secoes abaixo e rode: python operacoes.py
============================================================
"""
import sys
sys.path.insert(0, r'C:\\\\Users\\\\Kauan Fernandes\\\\Desktop\\\\meep_eventos\\\\core')
from imagens import alterar_imagens_em_massa
from renomear import renomear_em_massa
from duplicar import duplicar_item
from cardapio import atualizar_preco_em_massa
from meep_client import MeepPortalClient

# 1. ALTERAR PRECOS  ->  "Nome do produto": novo_preco
PRECOS = {{
    # "RED BULL": 30.00,
}}

# 2. RENOMEAR ITENS  ->  "Nome atual": "Nome novo"
RENOMEAR = {{
    # "AGUA": "AGUA MINERAL",
}}

# 3. DUPLICAR ITENS  ->  "Nome do produto": "Nome da copia"
DUPLICAR = {{
    # "GATORADE": "GATORADE PREMIUM",
}}

# 4. ALTERAR IMAGENS  ->  "Nome do produto": r"C:\\\\caminho\\\\foto.jpg"
IMAGENS = {{
    # "RED BULL": r"C:\\\\Users\\\\Kauan Fernandes\\\\Desktop\\\\redbull.jpg",
}}

# === EXECUCAO ===
client = MeepPortalClient()
if PRECOS:
    print("\\n=== PRECOS ===")
    for nome, preco in PRECOS.items():
        atualizar_preco_em_massa(client, [nome], preco)
if RENOMEAR:
    print("\\n=== RENOMEAR ===")
    renomear_em_massa(RENOMEAR)
if DUPLICAR:
    print("\\n=== DUPLICAR ===")
    for nome, novo in DUPLICAR.items():
        duplicar_item(nome, novo)
if IMAGENS:
    print("\\n=== IMAGENS ===")
    alterar_imagens_em_massa(IMAGENS)
print("\\nConcluido!")
'''

novos = 0
existentes = 0

for local in locais:
    local_id = local.get('localId', '')
    nome = local.get('nomeLocal', 'sem_nome').strip()
    tipo = 'EVENTO' if local.get('evento') else 'LOCAL'

    nome_pasta = nome
    for c in ['/', '\\', ':', '*', '?', '"', '<', '>', '|']:
        nome_pasta = nome_pasta.replace(c, '-')
    nome_pasta = nome_pasta.strip()

    pasta = os.path.join(BASE, nome_pasta)

    if os.path.exists(pasta):
        # Atualizar token no .env existente
        env = os.path.join(pasta, '.env')
        if os.path.exists(env):
            with open(env) as f:
                conteudo = f.read()
            linhas = []
            for linha in conteudo.splitlines():
                if linha.startswith('MEEP_TOKEN='):
                    linhas.append(f'MEEP_TOKEN={token}')
                else:
                    linhas.append(linha)
            with open(env, 'w') as f:
                f.write('\n'.join(linhas))
        print(f'  [atualizado] [{tipo}] {nome_pasta}')
        existentes += 1
    else:
        # Criar pasta nova
        os.makedirs(pasta, exist_ok=True)

        # .env
        with open(os.path.join(pasta, '.env'), 'w') as f:
            f.write(f"""MEEP_DEVICE_URL=https://device-configuration-api.meep.cloud/api
MEEP_DEVICE_LOCAL_ID=25ac8961-cca1-2562-2bcf-4d0abee98a50
MEEP_PORTAL_URL=https://app-prd-portal-v4-api.azurewebsites.net/api
MEEP_PORTAL_LOCAL_ID={local_id}
MEEP_TOKEN={token}
""")

        # operacoes.py
        with open(os.path.join(pasta, 'operacoes.py'), 'w') as f:
            f.write(TEMPLATE_OPERACOES.format(nome=nome))

        print(f'  [NOVO] [{tipo}] {nome_pasta}')
        novos += 1

print(f'\nResumo: {novos} novos | {existentes} atualizados')
print(f'Pasta: {BASE}')
