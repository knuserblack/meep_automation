import requests, re

r = requests.get('https://beta.portal.meep.com.br/static/js/main.bc21029d.js', timeout=60)
js = r.text

# Buscar todas as strings que seguem o padrão PalavraCapital/PalavraCapital
# no contexto de chamadas à API (próximas de azurewebsites ou fetch ou axios)
all_strings = re.findall(r'"([A-Z][a-z]+[A-Za-z]*/[A-Z][a-zA-Z]+(?:/[a-zA-Z]+)*)"', js)
uniq = sorted(set(all_strings))

# Filtrar os que parecem endpoints de API (não frases ou legendas)
api_like = [e for e in uniq if
    len(e) > 8 and
    not any(c in e for c in [' ', 'ç', 'ã', 'é', 'ê', 'ó']) and
    '/' in e
]

print('\n'.join(api_like))
print(f'\nTotal: {len(api_like)}')
