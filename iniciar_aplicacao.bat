@echo off
REM ============================================================
REM Arquivo: iniciar_aplicacao.bat
REM Descrição: Script para iniciar o Meeting Recorder
REM Uso: Duplo-clique para iniciar
REM ============================================================

setlocal enabledelayedexpansion

REM Detectar diretório do script
cd /d "%~dp0"

REM Cores (ANSI codes)
cls

echo.
echo ============================================================
echo   MEETING RECORDER - Gravador de Reunioes
echo ============================================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERRO: Python não encontrado!
    echo.
    echo Instale Python em: https://www.python.org/downloads/
    echo Não esqueça de marcar "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

echo [OK] Python detectado

REM Verificar se venv existe
if not exist "venv\Scripts\activate.bat" (
    echo [CRIANDO] Ambiente virtual...
    python -m venv venv
    if errorlevel 1 (
        echo ERRO: Falha ao criar ambiente virtual
        pause
        exit /b 1
    )
    echo [OK] Ambiente virtual criado
)

echo [ATIVANDO] Ambiente virtual...
call venv\Scripts\activate.bat

REM Verificar se dependências estão instaladas
python -c "import PyQt6" >nul 2>&1
if errorlevel 1 (
    echo [INSTALANDO] Dependências (primeira vez)...
    pip install --upgrade pip >nul 2>&1
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERRO: Falha ao instalar dependências
        pause
        exit /b 1
    )
    echo [OK] Dependências instaladas
) else (
    echo [OK] Dependências verificadas
)

REM Verificar se .env existe
if not exist ".env" (
    echo.
    echo [AVISO] Arquivo .env não encontrado!
    echo.
    echo 1. Copiar .env.example para .env:
    copy .env.example .env >nul
    echo    copy .env.example .env
    echo.
    echo 2. Editar arquivo .env e adicionar sua chave OpenAI:
    echo    OPENAI_API_KEY=sk-seu-token-aqui
    echo.
    echo Obtém uma chave em: https://platform.openai.com/api-keys
    echo.
)

REM Verificar se API key está configurada
for /f "tokens=2 delims==" %%A in ('findstr /R "OPENAI_API_KEY=" .env') do set API_KEY=%%A

if "!API_KEY!"=="" (
    echo [AVISO] Chave OpenAI não configurada em .env!
    echo.
    echo Edite o arquivo .env e adicione:
    echo OPENAI_API_KEY=sk-seu-token-aqui
    echo.
    echo Continuar mesmo assim? (S/N)
    set /p choice=
    if /i not "!choice!"=="S" (
        exit /b 0
    )
) else if "!API_KEY!"=="your_api_key_here" (
    echo [AVISO] Chave OpenAI não configurada (ainda é o padrão)!
    echo.
    echo Edite o arquivo .env com sua chave real
    echo.
)

echo.
echo ============================================================
echo   Iniciando Meeting Recorder...
echo ============================================================
echo.

REM Executar a aplicação
python main.py

REM Ao fechar a aplicação
echo.
echo Aplicação encerrada
echo.
pause
