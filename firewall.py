
import json
import ipaddress
from pathlib import Path

from motor_ids import (
    carregar_json,
    gerar_eventos,
    analisar_eventos
)

BASE = Path(__file__).resolve().parent


# Identificar o segmento de um endereco IP
def identificar_zona(ip, rede):

    endereco = ipaddress.ip_address(ip)

    for segmento in rede["segmentos"]:

        if endereco in ipaddress.ip_network(segmento["rede"]):
            return segmento["id"]

    return "externa"


# Avaliar as politicas do firewall
def avaliar_firewall(evento, rede):

    origem = identificar_zona(evento["origem"], rede)
    destino = identificar_zona(evento["destino"], rede)

    porta = evento["porta"]
    protocolo = evento["protocolo"]

    dmz = next(
        s for s in rede["segmentos"]
        if s["id"] == "dmz"
    )

    servidor_web = dmz["servidor_web"]

    # Isolamento do Wi-Fi de visitantes
    if origem == "wifi" and destino != "externa":
        return False, "Isolamento do Wi-Fi"

    # Acesso web dos visitantes a Internet
    if origem == "wifi" and destino == "externa":
        if protocolo == "TCP" and porta in (80, 443):
            return True, "Acesso web a Internet"

    # Acesso autorizado ao servidor web
    if origem in ("externa", "admin"):
        if evento["destino"] == servidor_web:
            if protocolo == "TCP" and porta in (80, 443):
                return True, "Servico web autorizado"

    # Acesso autorizado ao gateway VPN
    if origem == "externa":
        if evento["destino"] == "172.16.10.30":
            if protocolo == "UDP" and porta == 1194:
                return True, "Servico VPN autorizado"

    # Politica por defeito
    return False, "Default Deny"


# Simular o firewall em modo IDS ou IPS
def simular(modo):

    if modo not in ("IDS", "IPS"):
        raise ValueError("Modo invalido")

    rede = carregar_json("rede.json")
    cenarios = carregar_json("cenarios.json")["cenarios"]

    registos = []
    todos_alertas = []

    for cenario in cenarios:

        eventos = gerar_eventos(cenario)
        permitidos = []

        # Primeira fase: filtragem do firewall
        for evento in eventos:

            permitido, motivo = avaliar_firewall(evento, rede)

            if permitido:
                permitidos.append(evento)

            else:
                registos.append({
                    **evento,
                    "cenario": cenario["nome"],
                    "modo": modo,
                    "acao": "BLOQUEADO_FIREWALL",
                    "motivo": motivo
                })

        # Segunda fase: analise dos eventos autorizados
        alertas = analisar_eventos(permitidos)

        todos_alertas.extend(alertas)

        for evento in permitidos:

            detecoes = [
                a for a in alertas
                if a["segundo"] == evento["segundo"]
            ]

            detecao_nids = any(
                a["sensor"] == "NIDS"
                for a in detecoes
            )

            # Terceira fase: resposta do IPS
            if modo == "IPS" and detecao_nids:

                acao = "BLOQUEADO_IPS"
                motivo = "Assinatura ou regra NIDS detetada"

            elif detecoes:

                acao = "PERMITIDO"
                motivo = "Alerta gerado sem bloqueio automatico"

            else:

                acao = "PERMITIDO"
                motivo = "Comunicacao autorizada"

            registos.append({
                **evento,
                "cenario": cenario["nome"],
                "modo": modo,
                "acao": acao,
                "motivo": motivo
            })

    resumo = {
        "modo": modo,
        "eventos": len(registos),
        "alertas": len(todos_alertas),
        "permitidos": sum(
            r["acao"] == "PERMITIDO"
            for r in registos
        ),
        "bloqueados_firewall": sum(
            r["acao"] == "BLOQUEADO_FIREWALL"
            for r in registos
        ),
        "bloqueados_ips": sum(
            r["acao"] == "BLOQUEADO_IPS"
            for r in registos
        )
    }

    return {
        "resumo": resumo,
        "registos": registos,
        "alertas": todos_alertas
    }


# Apresentar os resultados no terminal
def apresentar(resultado):

    resumo = resultado["resumo"]

    print("\n" + "=" * 65)
    print("TEJOLOG - FIREWALL E", resumo["modo"])
    print("=" * 65)

    for registo in resultado["registos"]:

        print(
            f'[{registo["acao"]}] '
            f'{registo["origem"]} -> '
            f'{registo["destino"]} | '
            f'{registo["motivo"]}'
        )

    print("\n--- RELATORIO FINAL ---")

    print("Modo:", resumo["modo"])
    print("Eventos analisados:", resumo["eventos"])
    print("Alertas gerados:", resumo["alertas"])
    print("Eventos permitidos:", resumo["permitidos"])
    print("Bloqueados pelo firewall:",
          resumo["bloqueados_firewall"])
    print("Bloqueados pelo IPS:",
          resumo["bloqueados_ips"])

    print("=" * 65)


# Executar os dois modos
if __name__ == "__main__":

    resultado_ids = simular("IDS")
    resultado_ips = simular("IPS")

    apresentar(resultado_ids)
    apresentar(resultado_ips)

    pasta_logs = BASE / "logs"
    pasta_logs.mkdir(exist_ok=True)

    ficheiro = pasta_logs / "firewall_resultados.json"

    with ficheiro.open("w", encoding="utf-8") as f:

        json.dump(
            {
                "IDS": resultado_ids,
                "IPS": resultado_ips
            },
            f,
            indent=4,
            ensure_ascii=False
        )

    print("\n[OK] Simulacao concluida.")
    print("[OK] Resultados guardados em:", ficheiro)
