"""
Automações de usuários do portal Meep.
"""

import json
from meep_client import MeepPortalClient


def listar_usuarios(client: MeepPortalClient):
    return client.get("Users", params={"localId": client.local_id, "page": 1, "pageSize": 300})


def buscar_usuario(client: MeepPortalClient, user_id: str):
    return client.get(f"Users/{user_id}", params={"localId": client.local_id})


def criar_usuario(client: MeepPortalClient, nome: str, email: str, role: str, senha: str = None):
    payload = {"name": nome, "email": email, "role": role, "localId": client.local_id}
    if senha:
        payload["password"] = senha
    return client.post("Users", payload)


def atualizar_permissao(client: MeepPortalClient, user_id: str, novo_role: str):
    usuario = buscar_usuario(client, user_id)
    usuario["role"] = novo_role
    return client.put(f"Users/{user_id}", usuario)


def desativar_usuario(client: MeepPortalClient, user_id: str):
    return client.put(f"Users/{user_id}/deactivate", {})


if __name__ == "__main__":
    client = MeepPortalClient()
    print("=== Usuários ===")
    print(json.dumps(listar_usuarios(client), indent=2, ensure_ascii=False))
