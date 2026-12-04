
import json
import ipaddress
from pathlib import Path
from collections import defaultdict

BASE = Path(__file__).resolve().parent


# Carregar ficheiros JSON
def carregar_json(nome):
    caminho = BASE / "dados" / nome

    with caminho.open("r", encoding="utf-8") as f:
        return json.load(f)


# Gerar eventos sinteticos de um cenario
def gerar_eventos(cenario):
    eventos = []

    for segundo in range(cenario["repeticoes"]):
        evento = cenario["evento"].copy()
        evento["segundo"] = segundo
        eventos.append(evento)

    return eventos


# Motor de detecao de intrusoes
def analisar_eventos(eventos):

    regras = carregar_json("regras.json")["regras"]
    historico = defaultdict(list)
    alertas = []

    for evento in eventos:

        for regra in regras:

            if not regra["ativa"]:
                continue

            if evento["tipo"] != regra["evento"]:
                continue

            detetado = False

            # Detecao por assinatura
            if regra["tipo"] == "assinatura":

                detetado = (
                    regra["assinatura"].lower()
                    in evento["mensagem"].lower()
                )

            # Detecao por frequencia
            elif regra["tipo"] == "frequencia":

                chave = (
                    regra["id"],
                    evento["origem"],
                    evento["destino"]
                )

                agora = evento["segundo"]
                janela = regra["janela_segundos"]

                historico[chave] = [
                    t for t in historico[chave]
                    if agora - t < janela
                ]

                historico[chave].append(agora)

                detetado = (
                    len(historico[chave]) == regra["limite"]
                )

            # Detecao entre segmentos de rede
            elif regra["tipo"] == "segmentos":

                origem = ipaddress.ip_address(
                    evento["origem"]
                )

                destino = ipaddress.ip_address(
                    evento["destino"]
                )

                rede_origem = ipaddress.ip_network(
                    regra["rede_origem"]
                )

                rede_destino = ipaddress.ip_network(
                    regra["rede_destino"]
                )

                detetado = (
                    origem in rede_origem
                    and destino in rede_destino
                )

            # Criar alerta
            if detetado:

                alerta = {
                    "regra": regra["id"],
                    "ameaca": regra["nome"],
                    "sensor": regra["sensor"],
                    "gravidade": regra["gravidade"],
                    "origem": evento["origem"],
                    "destino": evento["destino"],
                    "segundo": evento["segundo"],
                    "acao": "ALERTA IDS"
                }

                alertas.append(alerta)

    return alertas


# Executar todos os cenarios de teste
def executar_testes():

    cenarios = carregar_json("cenarios.json")["cenarios"]

    total_eventos = 0
    todos_alertas = []

    print("=" * 65)
    print("TEJOLOG CYBER DEFENSE LAB - V1.0")
    print("MOTOR DE DETECAO IDS")
    print("=" * 65)

    for cenario in cenarios:

        eventos = gerar_eventos(cenario)
        alertas = analisar_eventos(eventos)

        total_eventos += len(eventos)
        todos_alertas.extend(alertas)

        print("\nCenario:", cenario["nome"])
        print("Eventos analisados:", len(eventos))

        if not alertas:
            print("[OK] Nenhum alerta gerado.")

        for alerta in alertas:

            print(
                f'[{alerta["gravidade"]}] '
                f'{alerta["ameaca"]}'
            )

            print("  Regra:", alerta["regra"])
            print("  Sensor:", alerta["sensor"])
            print("  Origem:", alerta["origem"])
            print("  Destino:", alerta["destino"])
            print("  Acao:", alerta["acao"])

    # Guardar alertas num ficheiro de log
    pasta_logs = BASE / "logs"
    pasta_logs.mkdir(exist_ok=True)

    ficheiro = pasta_logs / "alertas_ids.jsonl"

    with ficheiro.open("w", encoding="utf-8") as f:

        for alerta in todos_alertas:
            f.write(json.dumps(alerta) + "\n")

    print("\n" + "=" * 65)
    print("RELATORIO FINAL")
    print("=" * 65)

    print("Cenarios executados:", len(cenarios))
    print("Total de eventos:", total_eventos)
    print("Total de alertas:", len(todos_alertas))
    print("Log guardado em:", ficheiro)

    print("=" * 65)


if __name__ == "__main__":
    executar_testes()
