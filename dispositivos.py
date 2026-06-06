"""
Automações de dispositivos/terminais Meep.
"""

import json
from meep_client import MeepDeviceClient


def listar_solicitacoes_navigator(client: MeepDeviceClient):
    return client.get("terminal/navigatorSolicitations")


def listar_terminais(client: MeepDeviceClient):
    return client.get("terminals")


def buscar_terminal(client: MeepDeviceClient, terminal_id: str):
    return client.get(f"terminals/{terminal_id}")


def atualizar_config_terminal(client: MeepDeviceClient, terminal_id: str, config: dict):
    terminal = buscar_terminal(client, terminal_id)
    terminal.update(config)
    return client.put(f"terminals/{terminal_id}", terminal)


def aprovar_solicitacao(client: MeepDeviceClient, solicitacao_id: str):
    return client.post(f"terminal/navigatorSolicitations/{solicitacao_id}/approve", {})


def rejeitar_solicitacao(client: MeepDeviceClient, solicitacao_id: str):
    return client.post(f"terminal/navigatorSolicitations/{solicitacao_id}/reject", {})


def aprovar_todas_solicitacoes(client: MeepDeviceClient):
    solicitacoes = listar_solicitacoes_navigator(client)
    pendentes = solicitacoes if isinstance(solicitacoes, list) else solicitacoes.get("items", [])
    resultados = []
    for s in pendentes:
        sid = s.get("id")
        try:
            aprovar_solicitacao(client, sid)
            resultados.append({"id": sid, "ok": True})
        except Exception as e:
            resultados.append({"id": sid, "ok": False, "erro": str(e)})
    return resultados


if __name__ == "__main__":
    client = MeepDeviceClient()
    print("=== Solicitações de terminais ===")
    print(json.dumps(listar_solicitacoes_navigator(client), indent=2, ensure_ascii=False))
