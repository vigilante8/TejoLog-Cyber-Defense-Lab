import json
import ipaddress
import sys
from pathlib import Path
from itertools import combinations

def main():
    # Localizar a pasta principal do projeto
    BASE = Path(__file__).resolve().parent.parent

    # Localizar o ficheiro de configuracao
    ficheiro = BASE / "dados" / "rede.json"

    # Carregar os dados da rede
    with ficheiro.open("r", encoding="utf-8") as f:
        dados = json.load(f)

    print("=" * 65)
    print("TEJOLOG CYBER DEFENSE LAB")
    print("VALIDACAO DA INFRAESTRUTURA DE REDE")
    print("=" * 65)

    print("Empresa:", dados["empresa"]["nome"])
    print("Firewall:", dados["infraestrutura"]["firewall"]["nome"])

    redes = []
    erros = 0

    for segmento in dados["segmentos"]:

        rede = ipaddress.ip_network(segmento["rede"])
        redes.append((segmento["nome"], rede))

        print("\nSegmento:", segmento["nome"])
        print("Rede:", rede)
        print("Mascara:", rede.netmask)
        print("Broadcast:", rede.broadcast_address)
        print("Hosts utilizaveis:", rede.num_addresses - 2)

        for equipamento in segmento["equipamentos"]:
            print("  -", equipamento)

        print("Sensores propostos:")
        print("  ", ", ".join(segmento["sensores_propostos"]))

        print("[OK] Enderecamento valido.")

        if "servidor_web" in segmento:
            ip = ipaddress.ip_address(segmento["servidor_web"])

            if ip in rede:
                print("[OK] Servidor web pertence a DMZ.")
            else:
                print("[ERRO] Servidor web fora da rede.")
                erros += 1

    print("\n" + "-" * 65)
    print("VERIFICACAO DE SOBREPOSICAO DE REDES")
    print("-" * 65)

    for (nome1, rede1), (nome2, rede2) in combinations(redes, 2):

        if rede1.overlaps(rede2):
            print("[ERRO]", nome1, "sobrepoe-se a", nome2)
            erros += 1
        else:
            print("[OK]", nome1, "/", nome2)

    print("\n" + "=" * 65)
    print("Segmentos analisados:", len(redes))
    print("Erros encontrados:", erros)

    if erros == 0:
        print("[OK] Configuracao logica da rede validada.")
    else:
        print("[ERRO] Rever a configuracao da rede.")

    print("=" * 65)
    return 0 if erros == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
