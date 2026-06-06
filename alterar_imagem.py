"""
Uso:
    python alterar_imagem.py "Nome do Produto" "C:\caminho\da\imagem.jpg"

Exemplos:
    python alterar_imagem.py "RED BULL" "C:\Users\Kauan Fernandes\Desktop\redbull.jpg"
    python alterar_imagem.py "GATORADE" "C:\Users\Kauan Fernandes\Desktop\gatorade.png"
    python alterar_imagem.py "SMIRNOFF ICE" "C:\Users\Kauan Fernandes\Desktop\smirnoff.jpg"
"""

import sys
from imagens import alterar_imagem

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(1)

nome = sys.argv[1]
caminho = sys.argv[2]

print(f'Produto : {nome}')
print(f'Imagem  : {caminho}')
print()
alterar_imagem(nome, caminho)
