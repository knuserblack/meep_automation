from meep_client import MeepPortalClient

client = MeepPortalClient()
soft_drinks_id = '336c3870-91b3-4ba0-a56b-bad00ca47b5f'

r = client.get('Catalog/products', params={
    'disableError': 'false',
    'localId': client.local_id,
    'listId': 'undefined',
    'categoryLocalId': soft_drinks_id,
    'page': 1,
    'pageSize': 200,
    'keyword': '',
})
items = r.get('data', [])
print(f'Itens SOFT DRINKS: {len(items)}')

for item in items:
    nome_base = item['name'].strip()

    # 1. Duplicar com PREMIUM
    copia = dict(item)
    copia.pop('id', None)
    copia.pop('externalId', None)
    copia['localId'] = client.local_id
    copia['categoryId'] = item['category']['id']
    copia['name'] = nome_base + ' PREMIUM'
    resp_dup = client.session.post(f'{client.base_url}/Catalog/product', json=copia)
    if resp_dup.status_code in [200, 201]:
        print(f"  DUPLICADO: {copia['name']}")
    else:
        print(f"  ERRO DUPLICAR {resp_dup.status_code}: {resp_dup.text[:80]}")

    # 2. Renomear original como TRADICIONAL
    item['categoryId'] = item['category']['id']
    item['name'] = nome_base + ' TRADICIONAL'
    resp_upd = client.session.put(f"{client.base_url}/Catalog/product/{item['id']}", json=item)
    if resp_upd.status_code == 200:
        print(f"  RENOMEADO: {item['name']}")
    else:
        print(f"  ERRO RENOMEAR {resp_upd.status_code}: {resp_upd.text[:80]}")

print('\nConcluído.')
