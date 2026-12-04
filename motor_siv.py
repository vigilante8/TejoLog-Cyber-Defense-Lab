
import hashlib
import json
import sys
from pathlib import Path
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent

PASTA = BASE / "integridade"
PASTA_LOGS = BASE / "logs"

FICHEIRO = PASTA / "config_demo.txt"
BASELINE = PASTA / "baseline.json"
LOG = PASTA_LOGS / "siv_resultados.json"


# Calcular o hash SHA-256 de um ficheiro
def calcular_hash(caminho):

    return hashlib.sha256(
        caminho.read_bytes()
    ).hexdigest()


# Criar a referencia de integridade
def criar_baseline():

    dados = {
        "ficheiro": FICHEIRO.name,
        "algoritmo": "SHA-256",
        "hash_original": calcular_hash(FICHEIRO),
        "data": datetime.now(timezone.utc).isoformat()
    }

    BASELINE.write_text(
        json.dumps(dados, indent=4),
        encoding="utf-8"
    )

    return dados


# Verificar a integridade do ficheiro
def verificar_integridade():

    dados = json.loads(
        BASELINE.read_text(encoding="utf-8")
    )

    hash_original = dados["hash_original"]

    if not FICHEIRO.exists():

        hash_atual = None
        estado = "REMOVIDO"
        gravidade = "ALTA"

    else:

        hash_atual = calcular_hash(FICHEIRO)

        if hash_original == hash_atual:

            estado = "INTEGRO"
            gravidade = "INFO"

        else:

            estado = "ALTERADO"
            gravidade = "ALTA"

    return {
        "sensor": "SIV",
        "ficheiro": FICHEIRO.name,
        "algoritmo": "SHA-256",
        "hash_original": hash_original,
        "hash_atual": hash_atual,
        "estado": estado,
        "gravidade": gravidade,
        "data": datetime.now(timezone.utc).isoformat()
    }


# Apresentar o resultado no terminal
def apresentar(resultado):

    print("Ficheiro:", resultado["ficheiro"])
    print("Algoritmo:", resultado["algoritmo"])
    print("Hash original:", resultado["hash_original"])
    print("Hash atual:   ", resultado["hash_atual"])
    print("Gravidade:", resultado["gravidade"])

    if resultado["estado"] == "INTEGRO":

        print("[OK] Integridade confirmada.")

    elif resultado["estado"] == "REMOVIDO":

        print("[ALERTA] Ficheiro removido!")

    else:

        print("[ALERTA] Alteracao de ficheiro detetada!")

    print("-" * 65)


# Executar a demonstracao completa
def executar_demonstracao():

    PASTA.mkdir(exist_ok=True)
    PASTA_LOGS.mkdir(exist_ok=True)

    resultados = []

    print("=" * 65)
    print("TEJOLOG CYBER DEFENSE LAB - V1.0")
    print("SISTEMA DE VERIFICACAO DE INTEGRIDADE")
    print("=" * 65)

    # Criar um ficheiro exclusivo para demonstracao
    conteudo_original = (
        "EMPRESA=TejoLog\n"
        "FIREWALL=ATIVO\n"
        "POLITICA=DEFAULT_DENY\n"
        "MONITORIZACAO=ATIVA\n"
    )

    FICHEIRO.write_bytes(
        conteudo_original.encode("utf-8")
    )

    criar_baseline()

    print("\n[OK] Ficheiro de demonstracao criado.")
    print("[OK] Baseline SHA-256 criada.")

    # TESTE 1 - Ficheiro original
    print("\nTESTE 1 - FICHEIRO ORIGINAL")

    resultado = verificar_integridade()
    resultados.append(resultado)
    apresentar(resultado)

    # TESTE 2 - Alteracao do ficheiro
    print("\nTESTE 2 - ALTERACAO DO FICHEIRO")

    conteudo_alterado = conteudo_original.replace(
        "FIREWALL=ATIVO",
        "FIREWALL=INATIVO"
    )

    FICHEIRO.write_bytes(
        conteudo_alterado.encode("utf-8")
    )

    resultado = verificar_integridade()
    resultados.append(resultado)
    apresentar(resultado)

    # TESTE 3 - Restaurar o ficheiro original
    print("\nTESTE 3 - RESTAURO DO FICHEIRO")

    FICHEIRO.write_bytes(
        conteudo_original.encode("utf-8")
    )

    resultado = verificar_integridade()
    resultados.append(resultado)
    apresentar(resultado)

    # Criar o relatorio final
    resumo = {
        "verificacoes": len(resultados),
        "integros": sum(
            r["estado"] == "INTEGRO"
            for r in resultados
        ),
        "alterados": sum(
            r["estado"] == "ALTERADO"
            for r in resultados
        ),
        "alertas": sum(
            r["gravidade"] == "ALTA"
            for r in resultados
        )
    }

    relatorio = {
        "resumo": resumo,
        "resultados": resultados
    }

    LOG.write_text(
        json.dumps(relatorio, indent=4),
        encoding="utf-8"
    )

    print("\n" + "=" * 65)
    print("RELATORIO FINAL - SIV")
    print("=" * 65)

    print("Verificacoes:", resumo["verificacoes"])
    print("Resultados integros:", resumo["integros"])
    print("Alteracoes detetadas:", resumo["alterados"])
    print("Alertas gerados:", resumo["alertas"])
    print("Log guardado em:", LOG)

    print("=" * 65)

    return relatorio


if __name__ == "__main__":

    if len(sys.argv) == 1:

        executar_demonstracao()

    elif sys.argv[1:] == ["--verificar"]:

        if not BASELINE.exists():

            print("[ERRO] Executa primeiro a demonstracao.")
            sys.exit(1)

        apresentar(verificar_integridade())

    else:

        print("[ERRO] Argumento desconhecido.")
        print("Utiliza: python motor_siv.py --verificar")
        sys.exit(1)