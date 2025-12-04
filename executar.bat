@echo off
REM ============================================================
REM MEETING RECORDER - Gravador de Reunioes
REM ============================================================
REM Executavel simples que ativa venv e executa main.py

setlocal enabledelayedexpansion

cd /d "%~dp0"

REM Cores (usando findstr para simular)
echo.
echo ============================================================
echo   MEETING RECORDER - Gravador de Reunioes
echo ============================================================
echo.

REM Verificar se Python esta instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado
    echo        Instale Python de: https://www.python.org/downloads/
    pause
    exit /b 1
)
echo [OK] Python detectado

REM Verificar se venv existe
if not exist "venv" (
    echo [ATIVANDO] Criando ambiente virtual...
    python -m venv venv
    if errorlevel 1 (
        echo [ERRO] Falha ao criar venv
        pause
        exit /b 1
    )
    echo [OK] Ambiente virtual criado
    
    echo [INSTALANDO] Dependencias...
    call venv\Scripts\pip install --quiet -r requirements.txt
    if errorlevel 1 (
        echo [ERRO] Falha ao instalar dependencias
        pause
        exit /b 1
    )
    echo [OK] Dependencias instaladas
)

echo [ATIVANDO] Ambiente virtual...
call venv\Scripts\activate.bat

REM Verificar FFmpeg
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo [AVISO] FFmpeg nao encontrado no PATH
    echo         A aplicacao pode nao funcionar corretamente
    echo.
    echo Instale com: choco install ffmpeg
    echo Ou baixe em: https://ffmpeg.org/download.html
    echo.
    pause
)

echo [INICIANDO] Aplicacao...
echo ============================================================
echo.

REM Executar aplicacao
python main.py

REM Se chegou aqui, a aplicacao encerrou
echo.
echo ============================================================
echo Aplicacao encerrada
pause
