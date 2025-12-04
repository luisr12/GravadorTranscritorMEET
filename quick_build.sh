#!/bin/bash
# Script para compilar o instalador em macOS/Linux

echo "======================================================================"
echo "Meeting Recorder - Construtor de Instalador"
echo "======================================================================"
echo ""

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "ERRO: Python3 não está instalado"
    echo "Instale com: sudo apt-get install python3 (Linux) ou brew install python3 (macOS)"
    exit 1
fi

# Verificar se FFmpeg está instalado
if ! command -v ffmpeg &> /dev/null; then
    echo "AVISO: FFmpeg não foi encontrado"
    echo "Instale com: sudo apt-get install ffmpeg (Linux) ou brew install ffmpeg (macOS)"
    read -p "Deseja continuar mesmo assim? (s/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Ss]$ ]]; then
        exit 1
    fi
fi

cd "$(dirname "$0")"

echo "Iniciando compilação..."
echo ""

# Executar script de build
python3 build_installer.py

if [ $? -ne 0 ]; then
    echo ""
    echo "ERRO: Falha ao compilar"
    exit 1
fi

echo ""
echo "======================================================================"
echo "SUCESSO! Instalador criado"
echo "======================================================================"
echo ""
echo "Executável em: ./dist/MeetingRecorder"
echo ""

# Abrir pasta em macOS
if [[ "$OSTYPE" == "darwin"* ]]; then
    open ./dist
fi

# Abrir pasta em Linux
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    xdg-open ./dist 2>/dev/null || echo "Abra a pasta ./dist manualmente"
fi
