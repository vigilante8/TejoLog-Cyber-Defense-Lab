import hashlib
import json
import sys
from pathlib import Path
from datetime import datetime, timezone

from escrita_atomica import escrever_bytes, escrever_texto
from validacao_json import interpretar_json

BASE = Path(__file__).resolve().parent
PASTA = BASE / "integridade"
PASTA_LOGS = BASE / "logs"
FICHEIRO = PASTA / "config_demo.txt"
BASELINE = PASTA / "baseline.json"
LOG = PASTA_LOGS / "siv_resultados.json"

# Referencia fixa da configuracao de demonstracao da versao original.
# Nao protege contra um atacante capaz de alterar tambem o codigo confiavel.
HASH_REFERENCIA = "64682fa23b3719b203cbbaba97dbec2a295d2ffd46ff76cfecce6aedd6924d35"
CONTEUDO_ORIGINAL = (
    "EMPRESA=TejoLog\n"
    "FIREWALL=ATIVO\n"
    "POLITICA=DEFAULT_DENY\n"
    "MONITORIZACAO=ATIVA\n"
).encode("utf-8")


def calcular_hash(caminho):
    digest = hashlib.sha256()
    with caminho.open("rb") as ficheiro:
        for bloco in iter(lambda: ficheiro.read(65536), b""):
            digest.update(bloco)
    return digest.hexdigest()


def criar_baseline():
    if calcular_hash(FICHEIRO) != HASH_REFERENCIA:
        raise ValueError("Ficheiro diferente da referencia autorizada")
    dados = {
        "ficheiro": FICHEIRO.name,
        "algoritmo": "SHA-256",
        "hash_original": HASH_REFERENCIA,
        "data": datetime.now(timezone.utc).isoformat(),
    }
    escrever_texto(BASELINE, json.dumps(dados, indent=4))
    return dados


def validar_baseline():
    dados = interpretar_json(BASELINE.read_text(encoding="utf-8"), BASELINE.name)
    if not isinstance(dados, dict) or set(dados) != {
        "ficheiro", "algoritmo", "hash_original", "data"
    }:
        raise ValueError("Estrutura da baseline invalida")
    if (dados["ficheiro"] != FICHEIRO.name
            or dados["algoritmo"] != "SHA-256"
            or dados["hash_original"] != HASH_REFERENCIA):
        raise ValueError("Baseline diferente da referencia autorizada")
    if not isinstance(dados["data"], str):
        raise ValueError("Data da baseline invalida")
    if datetime.fromisoformat(dados["data"]).utcoffset() is None:
        raise ValueError("Data da baseline sem fuso horario")
    return dados


def resultado(estado, hash_atual=None):
    return {
        "sensor": "SIV",
        "ficheiro": FICHEIRO.name,
        "algoritmo": "SHA-256",
        "hash_original": HASH_REFERENCIA,
        "hash_atual": hash_atual,
        "estado": estado,
        "gravidade": "INFO" if estado == "INTEGRO" else "ALTA",
        "data": datetime.now(timezone.utc).isoformat(),
    }


def verificar_integridade():
    try:
        validar_baseline()
    except FileNotFoundError:
        return resultado("BASELINE_INDISPONIVEL")
    except OSError:
        return resultado("ERRO_LEITURA")
    except (ValueError, TypeError, RecursionError):
        return resultado("BASELINE_INVALIDA")
    try:
        hash_atual = calcular_hash(FICHEIRO)
    except FileNotFoundError:
        return resultado("REMOVIDO")
    except OSError:
        return resultado("ERRO_LEITURA")
    return resultado("INTEGRO" if hash_atual == HASH_REFERENCIA else "ALTERADO", hash_atual)


def apresentar(r):
    print("Ficheiro:", r["ficheiro"])
    print("Algoritmo:", r["algoritmo"])
    print("Hash original:", r["hash_original"])
    print("Hash atual:   ", r["hash_atual"])
    print("Estado:", r["estado"])
    print("Gravidade:", r["gravidade"])
    mensagens = {
        "INTEGRO": "[OK] Integridade confirmada.",
        "REMOVIDO": "[ALERTA] Ficheiro removido!",
        "ALTERADO": "[ALERTA] Alteracao de ficheiro detetada!",
        "BASELINE_INVALIDA": "[ALERTA] Baseline invalida ou adulterada!",
        "BASELINE_INDISPONIVEL": "[ALERTA] Baseline indisponivel!",
        "ERRO_LEITURA": "[ALERTA] Nao foi possivel verificar a integridade!",
    }
    print(mensagens[r["estado"]])
    print("-" * 65)


def executar_demonstracao():
    # Operacao explicita de demonstracao: repoe apenas o ficheiro de exemplo.
    if hashlib.sha256(CONTEUDO_ORIGINAL).hexdigest() != HASH_REFERENCIA:
        raise ValueError("Referencia de demonstracao inconsistente")
    PASTA.mkdir(exist_ok=True)
    PASTA_LOGS.mkdir(exist_ok=True)
    resultados = []
    print("=" * 65)
    print("TEJOLOG CYBER DEFENSE LAB - V1.0.1")
    print("SISTEMA DE VERIFICACAO DE INTEGRIDADE")
    print("=" * 65)
    escrever_bytes(FICHEIRO, CONTEUDO_ORIGINAL)
    criar_baseline()
    print("[OK] Ficheiro de demonstracao e baseline criados.")
    print("\nTESTE 1 - FICHEIRO ORIGINAL")
    resultados.append(verificar_integridade())
    apresentar(resultados[-1])
    try:
        print("\nTESTE 2 - ALTERACAO DO FICHEIRO")
        escrever_bytes(FICHEIRO, CONTEUDO_ORIGINAL.replace(b"FIREWALL=ATIVO", b"FIREWALL=INATIVO"))
        resultados.append(verificar_integridade())
        apresentar(resultados[-1])
    finally:
        escrever_bytes(FICHEIRO, CONTEUDO_ORIGINAL)
    print("\nTESTE 3 - RESTAURO DO FICHEIRO")
    resultados.append(verificar_integridade())
    apresentar(resultados[-1])
    resumo = {
        "verificacoes": len(resultados),
        "integros": sum(r["estado"] == "INTEGRO" for r in resultados),
        "alterados": sum(r["estado"] == "ALTERADO" for r in resultados),
        "alertas": sum(r["gravidade"] == "ALTA" for r in resultados),
    }
    relatorio = {"resumo": resumo, "resultados": resultados}
    escrever_texto(LOG, json.dumps(relatorio, indent=4))
    print("\nRELATORIO FINAL - SIV")
    print("Verificacoes:", resumo["verificacoes"])
    print("Resultados integros:", resumo["integros"])
    print("Alteracoes detetadas:", resumo["alterados"])
    print("Alertas gerados:", resumo["alertas"])
    print("Log guardado em:", LOG)
    return relatorio


def main(args):
    try:
        if args in ([], ["--demo"]):
            r = executar_demonstracao()
            return 0 if [x["estado"] for x in r["resultados"]] == ["INTEGRO", "ALTERADO", "INTEGRO"] else 2
        if args == ["--verificar"]:
            r = verificar_integridade()
            apresentar(r)
            if r["estado"] == "INTEGRO":
                return 0
            return 1 if r["estado"] in ("ALTERADO", "REMOVIDO") else 2
        print("[ERRO] Argumento desconhecido. Utiliza --verificar ou --demo.", file=sys.stderr)
        return 2
    except (OSError, ValueError, TypeError) as erro:
        print("[ERRO]", erro, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
