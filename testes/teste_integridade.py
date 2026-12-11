"""Testes isolados: nao alteram a baseline nem os logs do projeto."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import motor_siv as siv
from escrita_atomica import escrever_texto
from validacao_json import validar_dados, ErroValidacaoJSON


class TesteIntegridade(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        base = Path(pasta.name)
        p = patch.multiple(siv, PASTA=base / "integridade", PASTA_LOGS=base / "logs",
                           FICHEIRO=base / "integridade/config_demo.txt",
                           BASELINE=base / "integridade/baseline.json",
                           LOG=base / "logs/siv_resultados.json")
        p.start()
        self.addCleanup(p.stop)
        siv.PASTA.mkdir()
        siv.FICHEIRO.write_bytes(siv.CONTEUDO_ORIGINAL)
        siv.criar_baseline()

    def estado(self, esperado):
        r = siv.verificar_integridade()
        self.assertEqual(r["estado"], esperado)
        self.assertEqual(r["gravidade"], "INFO" if esperado == "INTEGRO" else "ALTA")
        validar_dados("/api/siv/estado", r)
        return r

    def test_integro_alterado_restaurado(self):
        self.estado("INTEGRO")
        siv.FICHEIRO.write_bytes(b"alterado")
        self.estado("ALTERADO")
        self.assertEqual(siv.main(["--verificar"]), 1)
        siv.FICHEIRO.write_bytes(siv.CONTEUDO_ORIGINAL)
        self.estado("INTEGRO")
        self.assertEqual(siv.main(["--verificar"]), 0)

    def test_removido(self):
        siv.FICHEIRO.unlink()
        self.assertIsNone(self.estado("REMOVIDO")["hash_atual"])
        self.assertEqual(siv.main(["--verificar"]), 1)

    def test_baseline_adulterada_com_ficheiro(self):
        dados = json.loads(siv.BASELINE.read_text())
        siv.FICHEIRO.write_bytes(b"alterado")
        dados["hash_original"] = hashlib.sha256(b"alterado").hexdigest()
        siv.BASELINE.write_text(json.dumps(dados))
        antes = siv.BASELINE.read_bytes()
        self.estado("BASELINE_INVALIDA")
        self.assertEqual(siv.main(["--verificar"]), 2)
        self.assertEqual(siv.BASELINE.read_bytes(), antes)
        with self.assertRaises(ValueError):
            siv.criar_baseline()

    def test_baseline_invalida(self):
        for conteudo in (b'{', b'[]', b'\xff', b'{"hash_original":1,"hash_original":2}'):
            with self.subTest(conteudo=conteudo):
                siv.BASELINE.write_bytes(conteudo)
                self.estado("BASELINE_INVALIDA")

    def test_baseline_ausente(self):
        siv.BASELINE.unlink()
        self.estado("BASELINE_INDISPONIVEL")
        self.assertEqual(siv.main(["--verificar"]), 2)
        self.assertFalse(siv.BASELINE.exists())

    def test_erro_leitura(self):
        with patch.object(siv, "calcular_hash", side_effect=PermissionError):
            self.estado("ERRO_LEITURA")

    def test_argumento_invalido(self):
        antes = siv.BASELINE.read_bytes()
        self.assertEqual(siv.main(["--verifica"]), 2)
        self.assertEqual(siv.BASELINE.read_bytes(), antes)

    def test_demonstracao(self):
        self.assertEqual(siv.main(["--demo"]), 0)
        r = json.loads(siv.LOG.read_text())
        validar_dados("/api/siv", r)
        self.assertEqual(r["resumo"], {"verificacoes":3,"integros":2,"alterados":1,"alertas":1})
        self.estado("INTEGRO")

    def test_escrita_atomica(self):
        caminho = siv.PASTA / "teste.json"
        escrever_texto(caminho, "original")
        with patch("escrita_atomica.os.replace", side_effect=OSError("simulado")):
            with self.assertRaises(OSError):
                escrever_texto(caminho, "novo")
        self.assertEqual(caminho.read_text(), "original")
        self.assertFalse(list(caminho.parent.glob(".tejolog-*.tmp")))
        escrever_texto(caminho, "novo")
        self.assertEqual(caminho.read_text(), "novo")

    def test_estado_inconsistente(self):
        r = self.estado("INTEGRO")
        r["gravidade"] = "ALTA"
        with self.assertRaises(ErroValidacaoJSON):
            validar_dados("/api/siv/estado", r)


if __name__ == "__main__":
    unittest.main(verbosity=2)
