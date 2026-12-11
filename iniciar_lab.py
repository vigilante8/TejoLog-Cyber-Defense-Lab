"""Arranque local e verificacao HTTP do proprio servidor."""
import argparse
import http.client
import json
import socket
import sys
import threading
import webbrowser

from verificar_ambiente import diagnosticar


def criar_servidor(host, porta, handler):
    from http.server import ThreadingHTTPServer

    class ServidorLocal(ThreadingHTTPServer):
        # No Windows, nao partilhar a porta com outro processo.
        allow_reuse_address = sys.platform != 'win32'
        allow_reuse_port = False

        def server_bind(self):
            if sys.platform == 'win32' and hasattr(socket, 'SO_EXCLUSIVEADDRUSE'):
                self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            super().server_bind()

    return ServidorLocal((host, porta), handler)


def confirmar_http(host, porta):
    # Ligacao direta ao loopback: nao usa proxies do sistema.
    ligacao = http.client.HTTPConnection(host, porta, timeout=5)
    try:
        ligacao.request('GET', '/api/status')
        resposta = ligacao.getresponse()
        dados = json.loads(resposta.read())
        return (resposta.status == 200 and isinstance(dados, dict)
                and dados.get('projeto') == 'TejoLog Cyber Defense Lab'
                and dados.get('estado') == 'ONLINE'
                and dados.get('servidor') == host
                and dados.get('porta') == porta)
    finally:
        ligacao.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description='Arranque local TejoLog')
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument('--teste-arranque', action='store_true',
                       help='Verifica o arranque HTTP e termina sem abrir navegador')
    grupo.add_argument('--sem-browser', action='store_true',
                       help='Mantem o servidor ativo sem abrir navegador')
    args = parser.parse_args(argv)
    if diagnosticar() != 0:
        return 1
    from servidor import HOST, PORTA, ServidorTejoLog
    url = f'http://{HOST}:{PORTA}'
    try:
        servidor = criar_servidor(HOST, PORTA, ServidorTejoLog)
    except OSError as erro:
        print(f'[ERRO] Nao foi possivel abrir {HOST}:{PORTA}: {erro}')
        print('[AVISO] Confirma se a porta esta ocupada. Nenhum processo foi terminado.')
        return 1
    with servidor:
        thread = threading.Thread(target=servidor.serve_forever, daemon=True)
        thread.start()
        try:
            if not confirmar_http(HOST, PORTA):
                print('[ERRO] Resposta HTTP de arranque inesperada.')
                return 1
            print('[OK] Arranque HTTP confirmado:', url)
            if args.teste_arranque:
                print('[OK] Teste de arranque concluido. A terminar o servidor.')
                return 0
            if not args.sem_browser:
                try:
                    if not webbrowser.open(url):
                        print('[AVISO] Abre manualmente:', url)
                except (OSError, webbrowser.Error) as erro:
                    print('[AVISO] Navegador:', erro, '- abre manualmente:', url)
            print('Servidor local ativo. Prima CTRL+C para terminar.')
            while thread.is_alive():
                thread.join(0.5)
            print('[ERRO] O servidor terminou inesperadamente.')
            return 1
        except KeyboardInterrupt:
            print('\n[OK] Encerramento solicitado.')
            return 0
        except (OSError, ValueError, http.client.HTTPException) as erro:
            print('[ERRO] Falha na verificacao HTTP:', erro)
            return 1
        finally:
            servidor.shutdown()
            thread.join()


if __name__ == '__main__':
    sys.exit(main())
