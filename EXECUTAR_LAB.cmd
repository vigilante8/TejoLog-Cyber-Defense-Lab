@echo off
setlocal
pushd "%~dp0" || exit /b 1
title TejoLog Cyber Defense Lab
set "PYTHON_CMD="
echo ============================================================
echo TEJOLOG CYBER DEFENSE LAB - ARRANQUE LOCAL
echo ============================================================
echo [1/2] A verificar um interpretador Python funcional...
where python >nul 2>&1
if not errorlevel 1 (
    python -c "import sys; sys.exit(0 if sys.version_info[:2] >= (3, 11) else 1)" >nul 2>&1
    if not errorlevel 1 set "PYTHON_CMD=python"
)
if not defined PYTHON_CMD (
    where py >nul 2>&1
    if not errorlevel 1 (
        py -3 -c "import sys; sys.exit(0 if sys.version_info[:2] >= (3, 11) else 1)" >nul 2>&1
        if not errorlevel 1 set "PYTHON_CMD=py -3"
    )
)
if not defined PYTHON_CMD (
    echo [ERRO] Python 3.11 ou superior nao encontrado ou nao funcional.
    echo Instala o Python oficial e verifica o PATH ou o comando py.
    set "RESULTADO=1"
    goto fim
)
echo [OK] Interpretador: %PYTHON_CMD%
%PYTHON_CMD% --version
echo [2/2] A iniciar o diagnostico e o servidor...
if /i "%~1"=="--teste-arranque" (
    %PYTHON_CMD% -u iniciar_lab.py --teste-arranque
) else (
    %PYTHON_CMD% -u iniciar_lab.py
)
set "RESULTADO=%ERRORLEVEL%"
:fim
if not "%RESULTADO%"=="0" echo [ERRO] Arranque terminou com codigo %RESULTADO%.
if /i not "%~1"=="--teste-arranque" pause
popd
exit /b %RESULTADO%
