"""
Cria estrutura de pastas para todos os eventos/locais do seu login.
"""
import os, shutil
from meep_client import MeepPortalClient

client = MeepPortalClient()

# Buscar todos os locais
r = client.get('Proprietario/BuscarLocaisOndeUsuarioEProprietario', params={'page': 0, 'pageSize': 100})
locais = r if isinstance(r, list) else r.get('data', [])
print(f'Total de locais: {len(locais)}\n')

BASE = r'C:\Users\Kauan Fernandes\Desktop\meep_eventos'
CORE = os.path.join(BASE, 'core')

# Criar pasta core com os scripts base
os.makedirs(CORE, exist_ok=True)

# Copiar arquivos core da pasta atual
scripts_core = ['meep_client.py', 'cardapio.py', 'imagens.py', 'dispositivos.py', 'usuarios.py', 'main.py', 'requirements.txt']
origem = r'C:\Users\Kauan Fernandes\Desktop\teste claude\meep_automation'
for f in scripts_core:
    src = os.path.join(origem, f)
    if os.path.exists(src):
        shutil.copy(src, os.path.join(CORE, f))
        print(f'  core/{f} copiado')

print()

# Criar pasta para cada local
for local in locais:
    local_id = local.get('localId', '')
    nome = local.get('nomeLocal', 'sem_nome').strip()
    tipo = 'EVENTO' if local.get('evento') else 'LOCAL'

    # Nome de pasta seguro
    nome_pasta = nome.replace('/', '-').replace('\\', '-').replace(':', '-').replace('*', '').replace('?', '').replace('"', '').replace('<', '').replace('>', '').replace('|', '').strip()
    pasta = os.path.join(BASE, nome_pasta)
    os.makedirs(pasta, exist_ok=True)

    # .env
    env_content = f"""MEEP_DEVICE_URL=https://device-configuration-api.meep.cloud/api
MEEP_DEVICE_LOCAL_ID=25ac8961-cca1-2562-2bcf-4d0abee98a50
MEEP_PORTAL_URL=https://app-prd-portal-v4-api.azurewebsites.net/api
MEEP_PORTAL_LOCAL_ID={local_id}
MEEP_TOKEN=cole_seu_token_aqui
"""
    with open(os.path.join(pasta, '.env'), 'w') as f:
        f.write(env_content)

    # alterar_imagens.py
    img_script = f'''"""
Alterar imagens - {nome}
Edite o dicionario abaixo e rode: python alterar_imagens.py
"""
import sys
sys.path.insert(0, r'{CORE}')
from imagens import alterar_imagens_em_massa

PRODUTOS = {{
    "Nome do produto": r"C:\\caminho\\da\\imagem.jpg",
}}

alterar_imagens_em_massa(PRODUTOS)
'''
    with open(os.path.join(pasta, 'alterar_imagens.py'), 'w') as f:
        f.write(img_script)

    # alterar_precos.py
    preco_script = f'''"""
Alterar precos em massa - {nome}
Edite a lista e rode: python alterar_precos.py
"""
import sys
sys.path.insert(0, r'{CORE}')
from meep_client import MeepPortalClient
from cardapio import atualizar_preco_em_massa

# Lista: ["Nome do produto", novo_preco]
ALTERACOES = [
    ("Nome do produto", 29.90),
    ("Outro produto",   19.90),
]

client = MeepPortalClient()
for nome, preco in ALTERACOES:
    atualizar_preco_em_massa(client, [nome], preco)
'''
    with open(os.path.join(pasta, 'alterar_precos.py'), 'w') as f:
        f.write(preco_script)

    print(f'[{tipo}] {nome_pasta}/')

print(f'\nEstrutura criada em: {BASE}')
