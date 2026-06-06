"""
Alterar imagens de produtos do Meep.

Uso:
    from imagens import alterar_imagem, alterar_imagens_em_massa

Exemplos:
    alterar_imagem("SMIRNOFF ICE", r"C:\fotos\smirnoff.jpg")

    alterar_imagens_em_massa({
        "GATORADE":  r"C:\fotos\gatorade.jpg",
        "RED BULL":  r"C:\fotos\redbull.png",
    })
"""

import base64
import os
from meep_client import MeepPortalClient


def alterar_imagem(nome_produto: str, caminho_imagem: str):
    client = MeepPortalClient()

    # 1. Buscar produto pelo nome
    r = client.get('Catalog/products', params={
        'disableError': 'false',
        'localId': client.local_id,
        'listId': 'undefined',
        'keyword': nome_produto,
        'page': 1,
        'pageSize': 5,
    })
    itens = r.get('data', [])
    item = next((i for i in itens if i['name'].strip().lower() == nome_produto.strip().lower()), None)
    if not item:
        item = itens[0] if itens else None
    if not item:
        print(f"ERRO: produto '{nome_produto}' nao encontrado")
        return False

    product_id = item['id']

    # 2. Buscar dados completos do produto
    produto = client.get(f'Catalog/Product/{product_id}', params={'disableError': 'false'})

    # 3. Converter imagem para data URI (formato que o portal usa)
    ext = os.path.splitext(caminho_imagem)[1].lstrip('.').lower()
    mime = 'image/jpeg' if ext in ['jpg', 'jpeg'] else f'image/{ext}'
    with open(caminho_imagem, 'rb') as f:
        img_base64 = base64.b64encode(f.read()).decode('utf-8')
    data_uri = f'data:{mime};base64,{img_base64}'

    # 4. Enviar produto com imagem no campo correto
    produto['image'] = data_uri
    resp = client.session.put(
        f"{client.base_url}/Catalog/Product/{product_id}",
        params={'disableError': 'false'},
        json=produto
    )

    if resp.status_code == 200:
        print(f"OK: imagem de '{item['name']}' atualizada")
        return True
    else:
        print(f"ERRO {resp.status_code}: {resp.text[:150]}")
        return False


def alterar_imagens_em_massa(mapeamento: dict):
    """
    mapeamento = {
        "Nome do produto": r"C:\caminho\foto.jpg",
    }
    """
    for nome, caminho in mapeamento.items():
        if not os.path.exists(caminho):
            print(f"ARQUIVO NAO ENCONTRADO: {caminho}")
            continue
        alterar_imagem(nome, caminho)
