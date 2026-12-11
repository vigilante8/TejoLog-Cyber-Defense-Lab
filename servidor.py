import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from motor_siv import verificar_integridade
from validacao_json import ErroValidacaoJSON, ler_json, ler_jsonl, validar_dados


BASE = Path(__file__).resolve().parent

HOST = "127.0.0.1"
PORTA = 8000

TIMEOUT_HTTP = 10

HOSTS_AUTORIZADOS = {
    f"{HOST}:{PORTA}",
    f"localhost:{PORTA}"
}

CSP_POLICY = (
    "default-src 'self'; "
    "script-src 'self'; "
    "style-src 'self'; "
    "connect-src 'self'; "
    "img-src 'self' data:; "
    "object-src 'none'; "
    "frame-src 'none'; "
    "frame-ancestors 'none'; "
    "base-uri 'none'; "
    "form-action 'none'"
)

ROTAS_JSON = {
    "/api/rede": BASE / "dados" / "rede.json",
    "/api/regras": BASE / "dados" / "regras.json",
    "/api/cenarios": BASE / "dados" / "cenarios.json",
    "/api/firewall": BASE / "logs" / "firewall_resultados.json",
    "/api/siv": BASE / "logs" / "siv_resultados.json"
}

ROTAS_WEB = {
    "/": ("index.html", "text/html"),
    "/index.html": ("index.html", "text/html"),
    "/style.css": ("style.css", "text/css"),
    "/app.js": ("app.js", "application/javascript")
}


class ServidorTejoLog(BaseHTTPRequestHandler):

    timeout = TIMEOUT_HTTP

    def validar_host(self):
        hosts = self.headers.get_all("Host", [])
        return (
            len(hosts) == 1
            and hosts[0].strip().lower() in HOSTS_AUTORIZADOS
        )

    def parse_request(self):
        if not super().parse_request():
            return False

        if not self.validar_host():
            self.close_connection = True
            print("[SEGURANCA] Pedido com Host nao autorizado rejeitado.")
            self.responder_json({
                "erro": "Cabecalho HTTP Host nao autorizado"
            }, 400)
            return False

        return True

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", CSP_POLICY)
        super().end_headers()

    def responder(self, codigo, conteudo, tipo):
        # Nao tentar enviar uma segunda resposta se a ligacao falhar.
        try:
            self.send_response(codigo)
            self.send_header("Content-Type", tipo + "; charset=utf-8")
            self.send_header("Content-Length", str(len(conteudo)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(conteudo)
        except (OSError, TimeoutError):
            self.close_connection = True
            print("[AVISO] Ligacao interrompida ou expirada.")

    def responder_json(self, dados, codigo=200):
        conteudo = json.dumps(
            dados,
            ensure_ascii=False,
            indent=4,
            allow_nan=False
        ).encode("utf-8")
        self.responder(codigo, conteudo, "application/json")

    def do_GET(self):
        try:
            rota = urlsplit(self.path).path

            if rota == "/api/status":
                self.responder_json({
                    "projeto": "TejoLog Cyber Defense Lab",
                    "versao": "1.0.1",
                    "estado": "ONLINE",
                    "ambiente": "Laboratorio local",
                    "servidor": HOST,
                    "porta": PORTA
                })

            elif rota == "/api/alertas":
                self.responder_json(
                    ler_jsonl(BASE / "logs" / "alertas_ids.jsonl")
                )

            elif rota == "/api/siv/estado":
                self.responder_json(
                    validar_dados(rota, verificar_integridade())
                )

            elif rota in ROTAS_JSON:
                self.responder_json(ler_json(ROTAS_JSON[rota], rota))

            elif rota in ROTAS_WEB:
                nome, tipo = ROTAS_WEB[rota]
                self.responder(200, (BASE / nome).read_bytes(), tipo)

            else:
                self.responder_json({
                    "erro": "Recurso nao encontrado"
                }, 404)

        except FileNotFoundError:
            self.responder_json({
                "erro": "Ficheiro ainda nao disponivel"
            }, 404)

        except (ErroValidacaoJSON, UnicodeError) as erro:
            print("[VALIDACAO]", repr(erro))
            self.responder_json({
                "erro": "Dados internos invalidos"
            }, 500)

        except (OSError, ValueError, KeyError, TypeError, RecursionError) as erro:
            print("[ERRO]", repr(erro))
            self.responder_json({
                "erro": "Erro interno do laboratorio"
            }, 500)


def iniciar_servidor():
    servidor = ThreadingHTTPServer((HOST, PORTA), ServidorTejoLog)

    print("=" * 65)
    print("TEJOLOG CYBER DEFENSE LAB - V1.0.1")
    print("SERVIDOR WEB LOCAL")
    print("=" * 65)

    print("[OK] Servidor iniciado.")
    print("[OK] Endereco: http://127.0.0.1:8000")
    print("[OK] API: http://127.0.0.1:8000/api/status")
    print("[OK] Acesso limitado ao computador local.")

    print("-" * 65)
    print("MECANISMOS DE SEGURANCA HTTP")
    print("-" * 65)

    print("[OK] Validacao HTTP Host ativa.")
    print("[OK] Protecao contra clickjacking ativa.")
    print("[OK] Referrer-Policy ativa.")
    print("[OK] Content Security Policy ativa.")
    print("[OK] X-Content-Type-Options ativo.")
    print("[OK] Cache-Control: no-store.")
    print(f"[OK] Timeout HTTP: {TIMEOUT_HTTP} segundos.")
    print("[OK] Lista de rotas autorizadas ativa.")
    print("[OK] Validacao estrutural JSON/JSONL ativa.")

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
