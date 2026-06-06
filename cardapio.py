"""
Automações de cardápio: listar categorias e itens, editar, duplicar.
"""

import json
from meep_client import MeepPortalClient


def listar_categorias(client: MeepPortalClient):
    return client.get("Catalog/categories", params={
        "localId": client.local_id,
        "page": 1,
        "pageSize": 300,
        "disableError": "false",
    })


def listar_itens(client: MeepPortalClient, keyword: str = "", categoria_id: str = None):
    params = {
        "localId": client.local_id,
        "page": 1,
        "pageSize": 300,
        "keyword": keyword,
        "disableError": "false",
        "listId": "undefined",
    }
    if categoria_id:
        params["categoryLocalId"] = categoria_id
    return client.get("Catalog/products", params=params)


def buscar_item(client: MeepPortalClient, keyword: str):
    resultado = listar_itens(client, keyword=keyword)
    dados = resultado.get("data", [])
    if not dados:
        raise ValueError(f"Nenhum produto encontrado para '{keyword}'")
    return dados[0]


def atualizar_item(client: MeepPortalClient, item: dict, campos: dict):
    item = dict(item)
    item.update(campos)
    item["categoryId"] = item["category"]["id"]
    item_id = item["id"]
    return client.session.put(
        f"{client.base_url}/Catalog/product/{item_id}", json=item
    ).json()


def duplicar_item(client: MeepPortalClient, keyword: str, novo_nome: str = None):
    original = buscar_item(client, keyword)
    copia = dict(original)
    copia.pop("id", None)
    copia["localId"] = client.local_id
    copia["categoryId"] = copia["category"]["id"]
    copia["name"] = novo_nome or f"{original.get('name', 'Item')} (cópia)"
    return client.post("Catalog/product", copia)


def atualizar_preco_em_massa(client: MeepPortalClient, keywords: list, novo_preco: float):
    resultados = []
    for kw in keywords:
        try:
            item = buscar_item(client, kw)
            atualizar_item(client, item, {"value": novo_preco})
            resultados.append({"nome": item["name"], "ok": True, "novo_valor": novo_preco})
        except Exception as e:
            resultados.append({"nome": kw, "ok": False, "erro": str(e)})
    return resultados


def ativar_desativar_item(client: MeepPortalClient, keyword: str, ativo: bool):
    item = buscar_item(client, keyword)
    return atualizar_item(client, item, {"enabled": ativo})


if __name__ == "__main__":
    client = MeepPortalClient()
    print("=== Categorias do cardápio ===")
    cats = listar_categorias(client)
    print(json.dumps(cats, indent=2, ensure_ascii=False))
