
import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from motor_siv import verificar_integridade


BASE = Path(__file__).resolve().parent

HOST = "127.0.0.1"
PORTA = 8000


# Ler um ficheiro JSON
def ler_json(caminho):

    return json.loads(
        caminho.read_text(encoding="utf-8")
    )


# Ler os alertas do IDS
def ler_alertas():

    caminho = BASE / "logs" / "alertas_ids.jsonl"

    return [
        json.loads(linha)
        for linha in caminho.read_text(
            encoding="utf-8"
        ).splitlines()
        if linha.strip()
    ]


# Ficheiros disponibilizados pela API
ROTAS_JSON = {
    "/api/rede": BASE / "dados" / "rede.json",
    "/api/regras": BASE / "dados" / "regras.json",
    "/api/cenarios": BASE / "dados" / "cenarios.json",
    "/api/firewall": BASE / "logs" / "firewall_resultados.json",
    "/api/siv": BASE / "logs" / "siv_resultados.json"
}


# Ficheiros da interface web autorizados
ROTAS_WEB = {
    "/": ("index.html", "text/html"),
    "/index.html": ("index.html", "text/html"),
    "/style.css": ("style.css", "text/css"),
    "/app.js": ("app.js", "application/javascript")
}


class ServidorTejoLog(BaseHTTPRequestHandler):

    # Enviar resposta HTTP
    def responder(self, codigo, conteudo, tipo):

        self.send_response(codigo)

        self.send_header(
            "Content-Type",
            tipo + "; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(conteudo))
        )

        self.send_header(
            "Cache-Control",
            "no-store"
        )

        self.send_header(
            "X-Content-Type-Options",
            "nosniff"
        )

        self.end_headers()

        self.wfile.write(conteudo)


    # Enviar dados JSON
    def responder_json(self, dados, codigo=200):

        conteudo = json.dumps(
            dados,
            ensure_ascii=False,
            indent=4
        ).encode("utf-8")

        self.responder(
            codigo,
            conteudo,
            "application/json"
        )


    # Processar pedidos GET
    def do_GET(self):

        rota = urlsplit(self.path).path

        try:

            # Estado do servidor
            if rota == "/api/status":

                self.responder_json({
                    "projeto": "TejoLog Cyber Defense Lab",
                    "versao": "1.0",
                    "estado": "ONLINE",
                    "ambiente": "Laboratorio local",
                    "servidor": HOST,
                    "porta": PORTA
                })

            # Alertas do IDS
            elif rota == "/api/alertas":

                self.responder_json(
                    ler_alertas()
                )

            # Verificacao real de integridade
            elif rota == "/api/siv/estado":

                self.responder_json(
                    verificar_integridade()
                )

            # Dados e resultados do laboratorio
            elif rota in ROTAS_JSON:

                self.responder_json(
                    ler_json(ROTAS_JSON[rota])
                )

            # Interface HTML, CSS e JavaScript
            elif rota in ROTAS_WEB:

                nome, tipo = ROTAS_WEB[rota]

                caminho = BASE / nome

                self.responder(
                    200,
                    caminho.read_bytes(),
                    tipo
                )

            # Rota desconhecida
            else:

                self.responder_json({
                    "erro": "Recurso nao encontrado"
                }, 404)

        except FileNotFoundError:

            self.responder_json({
                "erro": "Ficheiro ainda nao disponivel"
            }, 404)

        except (OSError, ValueError, KeyError) as erro:

            print("[ERRO]", erro)

            self.responder_json({
                "erro": "Erro interno do laboratorio"
            }, 500)


# Iniciar o servidor local
def iniciar_servidor():

    servidor = ThreadingHTTPServer(
        (HOST, PORTA),
        ServidorTejoLog
    )

    print("=" * 65)
    print("TEJOLOG CYBER DEFENSE LAB - V1.0")
    print("SERVIDOR WEB LOCAL")
    print("=" * 65)

    print("[OK] Servidor iniciado.")
    print("[OK] Endereco: http://127.0.0.1:8000")
    print("[OK] API: http://127.0.0.1:8000/api/status")
    print("[OK] Acesso limitado ao computador local.")

    print("\nPrima CTRL+C para terminar.")
    print("=" * 65)

    try:

        servidor.serve_forever()

    except KeyboardInterrupt:

        print("\n[OK] Servidor terminado.")

    finally:

        servidor.server_close()


if __name__ == "__main__":

    iniciar_servidor()
