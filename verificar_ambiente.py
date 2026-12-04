
import sys
import platform
from pathlib import Path

print("=" * 60)
print("TEJOLOG CYBER DEFENSE LAB - V1.0")
print("Verificacao do ambiente de desenvolvimento")
print("=" * 60)

print("Sistema operativo:", platform.system())
print("Versao do Python:", platform.python_version())
print("Interpretador:", sys.executable)
print("Pasta do projeto:", Path(__file__).resolve().parent)
print("Pasta do terminal:", Path.cwd())

print("-" * 60)

if Path.cwd() == Path(__file__).resolve().parent:
    print("[OK] Pasta de trabalho correta.")
else:
    print("[AVISO] O terminal esta noutra pasta.")

print("[OK] Python executado com sucesso.")
print("[OK] Ambiente preparado para iniciar o projeto.")

print("=" * 60)
