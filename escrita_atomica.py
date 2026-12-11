"""Escrita atomica de ficheiros locais, sem dependencias externas."""
import os
import tempfile
import time
from pathlib import Path


def escrever_bytes(caminho, conteudo):
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    temporario = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb", dir=caminho.parent, prefix=".tejolog-",
            suffix=".tmp", delete=False
        ) as ficheiro:
            temporario = Path(ficheiro.name)
            ficheiro.write(conteudo)
            ficheiro.flush()
            os.fsync(ficheiro.fileno())
        # No Windows, um leitor pode impedir a substituicao momentaneamente.
        for tentativa in range(5):
            try:
                os.replace(temporario, caminho)
                break
            except PermissionError:
                if tentativa == 4:
                    raise
                time.sleep(0.05)
    finally:
        if temporario is not None:
            temporario.unlink(missing_ok=True)


def escrever_texto(caminho, conteudo):
    escrever_bytes(caminho, conteudo.encode("utf-8"))
