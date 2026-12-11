"""Validacao estrutural dos dados internos do TejoLog (biblioteca padrao)."""

import json
import math
from ipaddress import ip_address, ip_network


class ErroValidacaoJSON(ValueError):
    """Dados JSON invalidos ou incompativeis com o laboratorio."""


def falhar(local, mensagem):
    raise ErroValidacaoJSON(f"{local}: {mensagem}")


def inteiro(minimo=0, maximo=None):
    def validar(valor, local):
        if type(valor) is not int:
            falhar(local, "esperado inteiro")
        if valor < minimo or (maximo is not None and valor > maximo):
            falhar(local, "inteiro fora dos limites")
    return validar


def texto(valor, local):
    if not isinstance(valor, str) or not valor.strip():
        falhar(local, "esperado texto nao vazio")


def escolha(*opcoes):
    def validar(valor, local):
        if not isinstance(valor, str) or valor not in opcoes:
            falhar(local, "valor nao autorizado")
    return validar


def ip(valor, local):
    texto(valor, local)
    try:
        ip_address(valor)
    except ValueError:
        falhar(local, "endereco IP invalido")


def rede(valor, local):
    texto(valor, local)
    try:
        ip_network(valor, strict=True)
    except ValueError:
        falhar(local, "rede CIDR invalida")


def porta(valor, local):
    # ICMP nao utiliza portas TCP/UDP.
    if valor is not None:
        inteiro(0, 65535)(valor, local)


def objeto(campos, opcionais=None):
    def validar(valor, local):
        if not isinstance(valor, dict):
            falhar(local, "esperado objeto")
        for chave, regra in campos.items():
            if chave not in valor:
                falhar(f"{local}.{chave}", "campo obrigatorio em falta")
            verificar(valor[chave], regra, f"{local}.{chave}")
        for chave, regra in (opcionais or {}).items():
            if chave in valor:
                verificar(valor[chave], regra, f"{local}.{chave}")
    return validar


def lista(regra):
    def validar(valor, local):
        if not isinstance(valor, list):
            falhar(local, "esperada lista")
        for indice, item in enumerate(valor):
            verificar(item, regra, f"{local}[{indice}]")
    return validar


def verificar(valor, regra, local):
    if regra in (str, bool, int):
        if type(valor) is not regra:
            falhar(local, f"esperado {regra.__name__}")
    else:
        regra(valor, local)


def campos_texto(*nomes):
    return {nome: texto for nome in nomes}


def campos_contagem(*nomes):
    return {nome: inteiro() for nome in nomes}


def validar_regra(valor, local):
    objeto({
        **campos_texto("id", "nome", "sensor", "evento", "gravidade"),
        "tipo": escolha("frequencia", "assinatura", "segmentos"),
        "ativa": bool,
    })(valor, local)

    variantes = {
        "frequencia": {"limite": inteiro(1), "janela_segundos": inteiro(1)},
        "assinatura": {"assinatura": texto},
        "segmentos": {"rede_origem": rede, "rede_destino": rede},
    }
    objeto(variantes[valor["tipo"]])(valor, local)


EVENTO = {
    **campos_texto("tipo", "protocolo"),
    "origem": ip,
    "destino": ip,
    "porta": porta,
    "mensagem": str,
}

ALERTA = objeto({
    **campos_texto("regra", "ameaca", "sensor", "gravidade", "acao"),
    "origem": ip,
    "destino": ip,
    "segundo": inteiro(),
})

SEGMENTO = objeto({
    **campos_texto("id", "nome"),
    "rede": rede,
    "equipamentos": lista(texto),
    "sensores_propostos": lista(texto),
}, {"servidor_web": ip, "acesso": texto})

REDE = objeto({
    **campos_texto("projeto", "versao", "ambiente"),
    "empresa": objeto({
        **campos_texto("nome", "localizacao", "setor"),
        **campos_contagem("colaboradores", "orcamento_anual", "tecnicos_informatica"),
    }),
    "infraestrutura": objeto({
        "internet": objeto(campos_texto("tipo", "endereco")),
        "router": objeto(campos_texto("nome", "funcao")),
        "firewall": objeto(campos_texto("nome", "funcao", "politica_proposta")),
    }),
    "segmentos": lista(SEGMENTO),
    "monitorizacao_proposta": objeto(campos_texto(
        "nids", "hids", "siv", "siem", "modo_inicial", "modo_alternativo"
    )),
})

CENARIOS = objeto({
    "cenarios": lista(objeto({
        **campos_texto("id", "nome"),
        "repeticoes": inteiro(1),
        "evento": objeto(EVENTO),
    })),
})

REGRAS = objeto({"versao": texto, "regras": lista(validar_regra)})


def resultado_firewall(modo):
    return objeto({
        "resumo": objeto({
            "modo": escolha(modo),
            **campos_contagem("eventos", "alertas", "permitidos",
                              "bloqueados_firewall", "bloqueados_ips"),
        }),
        "registos": lista(objeto({
            **EVENTO,
            **campos_texto("cenario", "acao", "motivo"),
            "modo": escolha(modo),
            "segundo": inteiro(),
        })),
        "alertas": lista(ALERTA),
    })


FIREWALL = objeto({
    "IDS": resultado_firewall("IDS"),
    "IPS": resultado_firewall("IPS"),
})


def hash_texto_ou_nulo(valor, local):
    if valor is not None:
        if (not isinstance(valor, str) or len(valor) != 64
                or any(c not in "0123456789abcdef" for c in valor)):
            falhar(local, "hash SHA-256 invalido")


ESTADOS_SIV = ("INTEGRO", "ALTERADO", "REMOVIDO", "BASELINE_INVALIDA",
               "BASELINE_INDISPONIVEL", "ERRO_LEITURA")


def RESULTADO_SIV(valor, local):
    objeto({
        **campos_texto("sensor", "ficheiro", "data"),
        "algoritmo": escolha("SHA-256"),
        "estado": escolha(*ESTADOS_SIV),
        "gravidade": escolha("INFO", "ALTA"),
        "hash_original": hash_texto_ou_nulo,
        "hash_atual": hash_texto_ou_nulo,
    })(valor, local)
    estado = valor["estado"]
    original, atual = valor["hash_original"], valor["hash_atual"]
    if original is None:
        falhar(local, "referencia SHA-256 em falta")
    if valor["gravidade"] != ("INFO" if estado == "INTEGRO" else "ALTA"):
        falhar(local, "gravidade inconsistente")
    if estado == "INTEGRO" and atual != original:
        falhar(local, "hashes inconsistentes")
    if estado == "ALTERADO" and (atual is None or atual == original):
        falhar(local, "alteracao inconsistente")
    if estado not in ("INTEGRO", "ALTERADO") and atual is not None:
        falhar(local, "hash atual inesperado")


SIV = objeto({
    "resumo": objeto(campos_contagem("verificacoes", "integros", "alterados", "alertas")),
    "resultados": lista(RESULTADO_SIV),
})

SIV_ESTADO = RESULTADO_SIV


ESQUEMAS = {
    "/api/rede": REDE,
    "/api/regras": REGRAS,
    "/api/cenarios": CENARIOS,
    "/api/firewall": FIREWALL,
    "/api/siv": SIV,
    "/api/alertas": lista(ALERTA),
    "/api/siv/estado": SIV_ESTADO,
}


def validar_dados(rota, dados):
    verificar(dados, ESQUEMAS[rota], rota)
    return dados


def pares_sem_duplicados(pares):
    objeto_json = {}
    for chave, valor in pares:
        if chave in objeto_json:
            falhar("JSON", f"chave duplicada: {chave!r}")
        objeto_json[chave] = valor
    return objeto_json


def constante_invalida(valor):
    falhar("JSON", f"constante nao permitida: {valor}")


def decimal_finito(valor):
    numero = float(valor)
    if not math.isfinite(numero):
        falhar("JSON", "numero nao finito")
    return numero


def interpretar_json(conteudo, local):
    try:
        return json.loads(
            conteudo,
            object_pairs_hook=pares_sem_duplicados,
            parse_constant=constante_invalida,
            parse_float=decimal_finito,
        )
    except (ValueError, RecursionError) as erro:
        raise ErroValidacaoJSON(f"{local}: {erro}") from erro


def ler_json(caminho, rota):
    dados = interpretar_json(caminho.read_text(encoding="utf-8"), caminho.name)
    return validar_dados(rota, dados)


def ler_jsonl(caminho):
    alertas = []
    with caminho.open(encoding="utf-8") as ficheiro:
        for numero, linha in enumerate(ficheiro, 1):
            if linha.strip():
                local = f"{caminho.name}:{numero}"
                alerta = interpretar_json(linha, local)
                verificar(alerta, ALERTA, local)
                alertas.append(alerta)
    return alertas
