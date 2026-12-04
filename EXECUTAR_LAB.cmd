
@echo off
setlocal
title TejoLog Cyber Defense Lab - V1.0
color 0B

cd /d "%~dp0"

echo ============================================================
echo          TEJOLOG CYBER DEFENSE LAB - V1.0
echo ============================================================
echo.
echo Projeto academico - IEFP
echo UFCD 1486 - Gerir sistemas de detecao de intrusos
echo.

echo [1/4] A verificar o Python...

where python >nul 2>&1

if errorlevel 1 (
    echo [ERRO] Python nao encontrado.
    echo Instala o Python e adiciona-o ao PATH.
    pause
    exit /b 1
)

python --version

echo.
echo [2/4] A iniciar o servidor local...

start "TejoLog - Servidor" cmd /k python servidor.py

echo.
echo [3/4] A aguardar resposta do servidor...

powershell -NoProfile -Command "$url='http://127.0.0.1:8000/api/status'; for ($i=0; $i -lt 15; $i++) { try { $r=Invoke-RestMethod -Uri $url -TimeoutSec 2; if ($r.estado -eq 'ONLINE' -and $r.projeto -eq 'TejoLog Cyber Defense Lab') { exit 0 } } catch {}; Start-Sleep -Seconds 1 }; exit 1"

if errorlevel 1 (
    echo [ERRO] O servidor nao respondeu.
    echo Verifica a janela do servidor.
    pause
    exit /b 1
)

echo.
echo [4/4] A abrir o painel de monitorizacao...

start "" "http://127.0.0.1:8000"

echo.
echo ============================================================
echo [OK] Laboratorio iniciado com sucesso.
echo.
echo Endereco: http://127.0.0.1:8000
echo Ambiente: Simulacao local
echo.
echo Mantem a janela do servidor aberta.
echo Para terminar o servidor, utiliza CTRL+C.
echo ============================================================
echo.

pause
endlocal
