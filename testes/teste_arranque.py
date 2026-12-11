"""Testes de arranque em loopback, sem abrir navegador ou alterar dados reais."""
import contextlib
import io
from pathlib import Path
import socket
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import iniciar_lab
import servidor
import verificar_ambiente


class TesteArranque(unittest.TestCase):
    def test_diagnostico_real_sem_escrita(self):
        base = verificar_ambiente.BASE
        caminhos = [p for pasta in ('dados', 'logs', 'integridade')
                    for p in (base / pasta).glob('*') if p.is_file()]
        antes = {p: p.read_bytes() for p in caminhos}
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            self.assertEqual(verificar_ambiente.diagnosticar(), 0)
        self.assertIn('[OK] SIV: INTEGRO', saida.getvalue())
        self.assertEqual(antes, {p: p.read_bytes() for p in caminhos})

    def test_ficheiro_essencial_ausente(self):
        with tempfile.TemporaryDirectory() as pasta:
            with patch.object(verificar_ambiente, 'BASE', Path(pasta)):
                with contextlib.redirect_stdout(io.StringIO()) as saida:
                    self.assertEqual(verificar_ambiente.diagnosticar(), 1)
                self.assertIn('Ficheiro essencial em falta', saida.getvalue())

    def test_dados_invalidos_e_siv_em_alerta(self):
        with tempfile.TemporaryDirectory() as pasta:
            p = Path(pasta) / 'rede.json'
            p.write_text('{', encoding='utf-8')
            with patch.dict(servidor.ROTAS_JSON, {'/api/rede': p}):
                import motor_siv
                with patch.object(motor_siv, 'BASELINE', Path(pasta) / 'ausente.json'):
                    with contextlib.redirect_stdout(io.StringIO()) as saida:
                        self.assertEqual(verificar_ambiente.diagnosticar(), 0)
            self.assertIn('[AVISO] /api/rede', saida.getvalue())
            self.assertIn('BASELINE_INDISPONIVEL', saida.getvalue())
            self.assertEqual(p.read_text(encoding='utf-8'), '{')

    def test_http_servidor_proprio(self):
        with iniciar_lab.criar_servidor('127.0.0.1', 0, servidor.ServidorTejoLog) as httpd:
            porta = httpd.server_address[1]
            with patch.object(servidor, 'PORTA', porta), patch.object(
                    servidor, 'HOSTS_AUTORIZADOS', {f'127.0.0.1:{porta}'}):
                thread = threading.Thread(target=httpd.serve_forever, daemon=True)
                thread.start()
                try:
                    self.assertTrue(iniciar_lab.confirmar_http('127.0.0.1', porta))
                finally:
                    httpd.shutdown()
                    thread.join()

    def test_porta_ocupada(self):
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            sock.listen()
            porta = sock.getsockname()[1]
            with patch.object(servidor, 'PORTA', porta):
                with contextlib.redirect_stdout(io.StringIO()) as saida:
                    self.assertEqual(iniciar_lab.main(['--teste-arranque']), 1)
                self.assertIn('Nao foi possivel abrir', saida.getvalue())
            self.assertEqual(sock.getsockname()[1], porta)


if __name__ == '__main__':
    unittest.main(verbosity=2)
