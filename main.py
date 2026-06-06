"""
CLI para automações Meep.

Uso: python main.py <modulo> <acao> [args...]

  python main.py cardapio categorias
  python main.py cardapio itens
  python main.py cardapio itens <categoria_id>
  python main.py cardapio duplicar <item_id> "Novo Nome"
  python main.py cardapio preco_massa id1,id2,id3 29.90
  python main.py cardapio ativar <item_id>
  python main.py cardapio desativar <item_id>

  python main.py usuarios listar
  python main.py usuarios criar "Nome" "email@x.com" "operator"

  python main.py dispositivos solicitacoes
  python main.py dispositivos aprovar_todos
  python main.py dispositivos aprovar <solicitacao_id>
"""

import sys
import json
from meep_client import MeepPortalClient, MeepDeviceClient
import cardapio
import usuarios
import dispositivos


def print_json(data):
    print(json.dumps(data, indent=2, ensure_ascii=False))


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    modulo = sys.argv[1]
    acao = sys.argv[2]
    args = sys.argv[3:]

    if modulo == "cardapio":
        client = MeepPortalClient()
        if acao == "categorias":
            print_json(cardapio.listar_categorias(client))
        elif acao == "itens":
            cat_id = args[0] if args else None
            print_json(cardapio.listar_itens(client, cat_id))
        elif acao == "duplicar":
            nome = args[1] if len(args) > 1 else None
            print_json(cardapio.duplicar_item(client, args[0], nome))
        elif acao == "preco_massa":
            ids = args[0].split(",")
            print_json(cardapio.atualizar_preco_em_massa(client, ids, float(args[1])))
        elif acao == "ativar":
            print_json(cardapio.ativar_desativar_item(client, args[0], True))
        elif acao == "desativar":
            print_json(cardapio.ativar_desativar_item(client, args[0], False))
        else:
            print(f"Ação desconhecida: {acao}")

    elif modulo == "usuarios":
        client = MeepPortalClient()
        if acao == "listar":
            print_json(usuarios.listar_usuarios(client))
        elif acao == "criar":
            senha = args[3] if len(args) > 3 else None
            print_json(usuarios.criar_usuario(client, args[0], args[1], args[2], senha))
        elif acao == "permissao":
            print_json(usuarios.atualizar_permissao(client, args[0], args[1]))
        elif acao == "desativar":
            print_json(usuarios.desativar_usuario(client, args[0]))
        else:
            print(f"Ação desconhecida: {acao}")

    elif modulo == "dispositivos":
        client = MeepDeviceClient()
        if acao == "solicitacoes":
            print_json(dispositivos.listar_solicitacoes_navigator(client))
        elif acao == "terminais":
            print_json(dispositivos.listar_terminais(client))
        elif acao == "aprovar":
            print_json(dispositivos.aprovar_solicitacao(client, args[0]))
        elif acao == "rejeitar":
            print_json(dispositivos.rejeitar_solicitacao(client, args[0]))
        elif acao == "aprovar_todos":
            print_json(dispositivos.aprovar_todas_solicitacoes(client))
        else:
            print(f"Ação desconhecida: {acao}")

    else:
        print(f"Módulo desconhecido: {modulo}")
        print("Módulos disponíveis: cardapio, usuarios, dispositivos")


if __name__ == "__main__":
    main()
