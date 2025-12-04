@echo off
REM Script rápido para compilar o instalador
REM Duplo clique para executar

echo.
echo ====================================================================
echo Meeting Recorder - Construtor de Instalador
echo ====================================================================
echo.

cd /d "%~dp0"

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERRO: Python nao esta instalado ou nao esta no PATH
    echo Baixe em: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Verificar se FFmpeg está instalado
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo AVISO: FFmpeg nao foi encontrado no PATH
    echo Instale com: choco install ffmpeg
    echo Ou baixe em: https://ffmpeg.org/download.html
    echo.
    echo Deseja continuar mesmo assim? (S/N)
    set /p choice=
    if /i not "%choice%"=="S" exit /b 1
)

echo Iniciando compilacao...
echo.

REM Executar script de build
python build_installer.py

if errorlevel 1 (
    echo.
    echo ERRO: Falha ao compilar
    pause
    exit /b 1
)

echo.
echo ====================================================================
echo SUCESSO! Instalador criado
echo ====================================================================
echo.

REM Abrir pasta de distribuicao
start "" "%cd%\dist"

pause
