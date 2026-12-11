"""Testes de validacao JSON e respostas HTTP sem alterar dados reais."""

import copy
import http.client
import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))

import servidor
from validacao_json import (
    ErroValidacaoJSON, interpretar_json, ler_json, ler_jsonl, validar_dados
)


class TesteValidacaoJSON(unittest.TestCase):

    def test_ficheiros_reais(self):
        for rota, caminho in servidor.ROTAS_JSON.items():
            with self.subTest(rota=rota):
                ler_json(caminho, rota)
        ler_jsonl(BASE / "logs" / "alertas_ids.jsonl")

    def test_cenarios_invalidos(self):
        original = ler_json(BASE / "dados" / "cenarios.json", "/api/cenarios")
        casos = [
            {"cenarios": "invalido"},
            {"cenarios": [{}]},
        ]
        for chave, valor in [
            ("repeticoes", True),
            ("repeticoes", -1),
        ]:
            dados = copy.deepcopy(original)
            dados["cenarios"][0][chave] = valor
            casos.append(dados)
        dados = copy.deepcopy(original)
        dados["cenarios"][0]["evento"]["porta"] = 65536
        casos.append(dados)
        for dados in casos:
            with self.subTest(dados=dados):
                with self.assertRaises(ErroValidacaoJSON):
                    validar_dados("/api/cenarios", dados)

    def test_porta_nula(self):
        dados = ler_json(BASE / "dados" / "cenarios.json", "/api/cenarios")
        dados = copy.deepcopy(dados)
        dados["cenarios"][0]["evento"]["porta"] = None
        dados["cenarios"][0]["evento"]["protocolo"] = "ICMP"
        validar_dados("/api/cenarios", dados)

    def test_regra_incompleta(self):
        dados = ler_json(BASE / "dados" / "regras.json", "/api/regras")
        dados = copy.deepcopy(dados)
        dados["regras"][0]["tipo"] = "frequencia"
        dados["regras"][0].pop("limite", None)
        with self.assertRaises(ErroValidacaoJSON):
            validar_dados("/api/regras", dados)

    def test_json_invalido(self):
        for conteudo in (
            '{"x":',
            '{"x": 1, "x": 2}',
            '{"x": NaN}',
            '{"x": Infinity}',
            '{"x": 1e999}',
        ):
            with self.subTest(conteudo=conteudo):
                with self.assertRaises(ErroValidacaoJSON):
                    interpretar_json(conteudo, "teste")

    def test_jsonl_invalido(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "teste.jsonl"
            caminho.write_text('{"regra": "IDS-001"}\n', encoding="utf-8")
            with self.assertRaises(ErroValidacaoJSON):
                ler_jsonl(caminho)

    def test_api_dados_invalidos_e_recuperacao(self):
        rota = "/api/cenarios"
        original = ler_json(BASE / "dados" / "cenarios.json", rota)
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "cenarios.json"
            caminho.write_text('{"cenarios": "invalido"}', encoding="utf-8")
            httpd = servidor.ThreadingHTTPServer(
                ("127.0.0.1", 0), servidor.ServidorTejoLog
            )
            porta = httpd.server_address[1]
            thread = threading.Thread(target=httpd.serve_forever, daemon=True)

            def pedir():
                ligacao = http.client.HTTPConnection("127.0.0.1", porta, timeout=5)
                try:
                    ligacao.request("GET", rota)
                    resposta = ligacao.getresponse()
                    return (
                        resposta.status,
                        json.loads(resposta.read()),
                        resposta.getheader("Content-Security-Policy"),
                    )
                finally:
                    ligacao.close()

            with patch.dict(servidor.ROTAS_JSON, {rota: caminho}), \
                 patch.object(servidor, "HOSTS_AUTORIZADOS", {f"127.0.0.1:{porta}"}):
                thread.start()
                try:
                    codigo, dados, csp = pedir()
                    self.assertEqual(codigo, 500)
                    self.assertEqual(dados, {"erro": "Dados internos invalidos"})
                    self.assertIn("frame-ancestors 'none'", csp)

                    caminho.write_text('{"cenarios":', encoding="utf-8")
                    self.assertEqual(pedir()[0], 500)

                    caminho.unlink()
                    self.assertEqual(pedir()[0], 404)

                    caminho.write_text(json.dumps(original), encoding="utf-8")
                    codigo, dados, _ = pedir()
                    self.assertEqual(codigo, 200)
                    self.assertEqual(dados, original)
                finally:
                    httpd.shutdown()
                    thread.join(timeout=5)
                    httpd.server_close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
