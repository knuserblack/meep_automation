import requests, base64
from meep_client import MeepPortalClient

client = MeepPortalClient()
product_id = '73116928-a2d7-455d-9832-ff9ebb8778c0'  # GATORADE
produto = client.get(f'Catalog/Product/{product_id}', params={'disableError': 'false'})

caminho = r'C:\Users\Kauan Fernandes\Desktop\image-1780509465293.jpg'
with open(caminho, 'rb') as f:
    img_bytes = f.read()

img_b64 = base64.b64encode(img_bytes).decode('utf-8')
data_uri = f'data:image/jpeg;base64,{img_b64}'

blob_url = f'https://meepcustomblob.blob.core.windows.net/d27274a9-eb7a-855a-d8be-3a7404c9e85e/{product_id}_large.jpg'
antes = len(requests.get(blob_url).content)
print(f'Blob antes: {antes} bytes')

# Testar campo "image" com data URI (como readAsDataURL retorna)
for field in ['image', 'imageUrl', 'productImage', 'newImage', 'imageDataUrl', 'imageData', 'foto', 'file']:
    payload = dict(produto)
    payload[field] = data_uri
    resp = client.session.put(
        f"{client.base_url}/Catalog/Product/{product_id}",
        params={'disableError': 'false'},
        json=payload
    )
    depois = len(requests.get(blob_url).content)
    mudou = 'MUDOU!' if depois != antes else 'igual'
    print(f'{field}: {resp.status_code} | {mudou} ({depois}b)')
    if depois != antes:
        print(f'CAMPO CORRETO: {field}')
        break
