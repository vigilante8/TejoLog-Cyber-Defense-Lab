"""Diagnostico local, sem alterar dados ou gerar uma baseline."""
import platform
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
MIN_PYTHON = (3, 11)
FICHEIROS = (
    'servidor.py', 'motor_siv.py', 'motor_ids.py', 'firewall.py',
    'validacao_json.py', 'escrita_atomica.py', 'iniciar_lab.py',
    'index.html', 'style.css', 'app.js',
)


def diagnosticar():
    print('=' * 65)
    print('TEJOLOG - DIAGNOSTICO DO AMBIENTE')
    print('Sistema operativo:', platform.system())
    print('Versao do Python:', platform.python_version())
    print('Interpretador:', sys.executable)
    print('Pasta do projeto:', BASE)
    print('Pasta do terminal:', Path.cwd())
    if sys.version_info < MIN_PYTHON:
        print('[ERRO] Necessario Python 3.11 ou superior. Recomenda-se 3.14.')
        return 1
    erros = 0
    avisos = 0
    for nome in FICHEIROS:
        if not (BASE / nome).is_file():
            print('[ERRO] Ficheiro essencial em falta:', nome)
            erros += 1
    if erros:
        return 1
    try:
        import servidor
        from motor_siv import verificar_integridade
        from validacao_json import ler_json, ler_jsonl, validar_dados
    except (ImportError, OSError, SyntaxError) as erro:
        print('[ERRO] Nao foi possivel carregar os modulos:', erro)
        return 1
    for rota, caminho in servidor.ROTAS_JSON.items():
        try:
            ler_json(caminho, rota)
            print('[OK]', rota)
        except (OSError, ValueError, TypeError) as erro:
            print('[AVISO]', rota, '-', erro)
            avisos += 1
    try:
        ler_jsonl(BASE / 'logs' / 'alertas_ids.jsonl')
        print('[OK] /api/alertas')
    except (OSError, ValueError, TypeError) as erro:
        print('[AVISO] /api/alertas -', erro)
        avisos += 1
    try:
        estado = validar_dados('/api/siv/estado', verificar_integridade())['estado']
        if estado == 'INTEGRO':
            print('[OK] SIV: INTEGRO')
        else:
            print('[AVISO] SIV:', estado, '- nenhuma reposicao automatica.')
            avisos += 1
    except (OSError, ValueError, TypeError) as erro:
        print('[AVISO] SIV:', erro)
        avisos += 1
    print('Avisos:', avisos)
    print('[OK] Requisitos essenciais presentes. A porta sera verificada no arranque.')
    if avisos:
        print('[AVISO] O painel pode apresentar alertas ou dados indisponiveis.')
    return 0


if __name__ == '__main__':
    sys.exit(diagnosticar())
