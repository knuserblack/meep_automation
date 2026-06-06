"""
Altera imagens de varios produtos de uma vez.

Edite o dicionario PRODUTOS abaixo com:
    "Nome do produto no portal": r"C:\caminho\da\imagem.jpg"

Depois rode:
    python alterar_imagens.py
"""

from imagens import alterar_imagens_em_massa

# =============================================
# EDITE AQUI: produto -> caminho da imagem
# =============================================
PRODUTOS = {
    "RED BULL":     r"C:\Users\Kauan Fernandes\Desktop\redbull.jpg",
    "GATORADE":     r"C:\Users\Kauan Fernandes\Desktop\gatorade.jpg",
    "SMIRNOFF ICE": r"C:\Users\Kauan Fernandes\Desktop\smirnoff.jpg",
    "AGUA DE COCO": r"C:\Users\Kauan Fernandes\Desktop\agua_coco.jpg",
}
# =============================================

alterar_imagens_em_massa(PRODUTOS)
