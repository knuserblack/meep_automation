import requests, re

r = requests.get('https://beta.portal.meep.com.br/static/js/main.bc21029d.js', timeout=60)
js = r.text

# Buscar URLs completas do portal nos bundles
found = set()

# URLs completas azurewebsites
for m in re.finditer(r'azurewebsites\.net/api/([A-Za-z0-9/_\-?=&.%]+)', js):
    ep = m.group(1).split('"')[0].split("'")[0].split('`')[0].split('\\')[0]
    ep = ep.split('?')[0].rstrip('/')
    if ep and len(ep) > 3:
        found.add(('portal', ep))

# URLs completas meep.cloud
for m in re.finditer(r'meep\.cloud/api/([A-Za-z0-9/_\-?=&.%]+)', js):
    ep = m.group(1).split('"')[0].split("'")[0].split('`')[0].split('\\')[0]
    ep = ep.split('?')[0].rstrip('/')
    host_match = re.search(r'(device-configuration|crm|fidelity|plans|social|erp|menu)', m.group(0))
    host = host_match.group(1) if host_match else 'meep'
    if ep and len(ep) > 3:
        found.add((host, ep))

print("=== TODOS OS ENDPOINTS POR API ===\n")
by_host = {}
for host, ep in sorted(found):
    by_host.setdefault(host, set()).add(ep)

for host in sorted(by_host):
    print(f"[{host}]")
    for ep in sorted(by_host[host]):
        print(f"  {ep}")
    print()

print(f"Total: {sum(len(v) for v in by_host.values())} endpoints")
