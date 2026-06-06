from meep_client import MeepPortalClient

client = MeepPortalClient()
soft_drinks_id = '336c3870-91b3-4ba0-a56b-bad00ca47b5f'

r = client.get('Catalog/products', params={
    'disableError': 'false',
    'localId': client.local_id,
    'listId': 'undefined',
    'categoryLocalId': soft_drinks_id,
    'page': 1,
    'pageSize': 500,
    'keyword': '',
})
items = r.get('data', [])

premiums = [i for i in items if i['name'].strip().endswith('PREMIUM')]
tradicionais = [i for i in items if i['name'].strip().endswith('TRADICIONAL')]

print(f'PREMIUM (deletar): {len(premiums)} | TRADICIONAL (renomear): {len(tradicionais)}')

for item in premiums:
    resp = client.session.delete(f"{client.base_url}/Catalog/product/{item['id']}")
    status = 'OK' if resp.status_code in [200, 204] else f'ERRO {resp.status_code}'
    print(f"  {status}: {item['name']}")

for item in tradicionais:
    item['categoryId'] = item['category']['id']
    item['name'] = item['name'].strip().replace(' TRADICIONAL', '').strip()
    resp = client.session.put(f"{client.base_url}/Catalog/product/{item['id']}", json=item)
    status = 'OK' if resp.status_code == 200 else f'ERRO {resp.status_code}'
    print(f"  {status}: -> {item['name']}")

print('Concluído.')
