# 📖 REFERÊNCIA RÁPIDA - Comandos Essenciais

## 🔧 Setup Inicial

```powershell
# 1. Ir para pasta
cd "C:\Users\Luis Ricardo\OneDrive\Documentos(1)\Prodjeto"

# 2. Criar venv
python -m venv venv

# 3. Ativar venv
venv\Scripts\activate

# 4. Instalar dependências
pip install -r requirements.txt

# 5. Executar aplicação
python main.py
```

---

## 🎮 Usando a Aplicação

### Primeira Vez
1. Clique em **"Selecionar Dispositivo de Entrada"**
2. Escolha seu **microfone**
3. Clique **"Testar Áudio"** para verificar níveis
4. Clique **"Iniciar Gravação"**
5. Fale durante alguns segundos
6. Clique **"Parar Gravação"**
7. Aguarde transcrição (20-30 min para 1 hora)
8. Visualize resultado na aba **"Transcrição"**

### Reproduzir Gravação
```powershell
# Seus arquivos estão em:
recordings\
├── 2025-12-04_10-30-45_Reunião\
│   ├── audio.wav          (arquivo de áudio)
│   ├── transcript.txt     (transcrição)
│   └── metadata.json      (informações)
```

---

## 🐛 Troubleshooting Rápido

### Python não funciona
```powershell
# Verificar versão
python --version

# Se não encontrar:
# Baixe de: https://www.python.org/downloads/
# Marque: "Add Python to PATH"
```

### FFmpeg não funciona
```powershell
# Verificar
ffmpeg -version

# Instalar
choco install ffmpeg

# Ou adicionar manualmente ao PATH
```

### venv não ativa
```powershell
# Tente comando alternativo
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
. venv\Scripts\Activate.ps1
```

### Erro ao instalar pip
```powershell
# Atualizar pip
python -m pip install --upgrade pip

# Tentar novamente
pip install -r requirements.txt
```

### Nenhum áudio foi gravado
```powershell
# Verificar dispositivos
python check_audio_devices.py

# Procure por: "LOOPBACK/STEREO MIX DETECTADO"
```

### Transcrição muito lenta
- Use modelo "base" em vez de "large"
- Aumente RAM disponível
- Processe áudio em chunks menores

---

## 📁 Estrutura de Pastas

```
Prodjeto/
├── main.py                    (entrada da aplicação)
├── requirements.txt           (dependências)
├── executar.bat              (atalho para executar)
├── CONSTRUIR_INSTALADOR.bat  (criar .exe)
│
├── src/                      (código-fonte)
│   ├── audio_recorder.py     (gravação)
│   ├── audio_device_manager.py (dispositivos)
│   ├── meeting_recorder.py   (orquestrador)
│   └── stt_manager.py        (transcrição Whisper)
│
├── ui/                       (interface gráfica)
│   └── main_window.py        (PyQt6 interface)
│
├── config/                   (configurações)
│   └── settings.json         (ajustes da app)
│
├── recordings/               (gravações salvas)
│   └── 2025-12-04_10-30-45_Reunião/
│       ├── audio.wav
│       ├── transcript.txt
│       └── metadata.json
│
└── docs/                     (documentação)
    ├── GUIA_INSTALACAO_COMPLETO.md
    ├── INICIO_RAPIDO.md
    ├── GUIA_INSTALACAO.html
    └── CRIAR_INSTALADOR.md
```

---

## ⚙️ Configurações (config/settings.json)

```json
{
  "audio": {
    "sample_rate": 16000,      // Taxa de amostragem em Hz
    "channels": 1,             // 1=mono, 2=estéreo
    "chunk_size": 1024         // Tamanho do buffer
  },
  "stt": {
    "provider": "local-whisper",
    "language": "pt",          // pt=português, en=inglês
    "model_name": "base"       // tiny, base, small, medium, large
  },
  "meeting": {
    "title": "Meeting",
    "save_raw_audio": true,    // Salvar .wav
    "save_transcript": true    // Salvar .txt
  },
  "storage": {
    "base_dir": "./recordings" // Pasta de gravações
  }
}
```

---

## 📦 Dependências Principais

| Pacote | Versão | Propósito |
|--------|--------|----------|
| **PyQt6** | 6.7.1 | Interface gráfica |
| **sounddevice** | 0.4.6 | Captura de áudio |
| **numpy** | 1.26.2 | Processamento de áudio |
| **scipy** | 1.11.4 | Processamento avançado |
| **openai-whisper** | 20231117 | Transcrição IA |
| **librosa** | 0.10.0 | Análise de áudio |
| **silero-vad** | 5.1 | Detecção de voz |
| **ffmpeg-python** | 0.2.1 | Interface FFmpeg |

---

## 🎤 Modelos Whisper

| Modelo | Tamanho | Speed | Qualidade | RAM |
|--------|---------|-------|-----------|-----|
| **tiny** | 39MB | ⚡⚡⚡ | ⭐ | 1GB |
| **base** | 140MB | ⚡⚡ | ⭐⭐⭐ | 2GB |
| **small** | 466MB | ⚡ | ⭐⭐⭐⭐ | 3GB |
| **medium** | 769MB | 🐢 | ⭐⭐⭐⭐⭐ | 5GB |
| **large** | 2.9GB | 🐌 | ⭐⭐⭐⭐⭐ | 8GB+ |

**Recomendação:** Use **"base"** para 90% dos casos ⭐

---

## 📱 Idiomas Suportados

Whisper suporta 99 idiomas. Principais:

- **pt-BR** - Português (Brasil)
- **pt** - Português (genérico)
- **en** - Inglês
- **es** - Espanhol
- **fr** - Francês
- **de** - Alemão
- **it** - Italiano
- **ja** - Japonês
- **zh** - Chinês
- ... e muitos mais!

Configure em `config/settings.json` > `stt.language`

---

## 🚀 Compilar Executável (.exe)

```powershell
# Opção 1: Rápido
python build_installer_simple.py

# Opção 2: Duplo-clique
# Abra: CONSTRUIR_INSTALADOR.bat

# Resultado em:
# dist/MeetingRecorder.exe
```

---

## 📊 Capacidade de Gravação

| Recursos | Capacidade |
|----------|-----------|
| **RAM** | 40-140 horas (4-16GB) |
| **Disco** | ~115 MB por hora |
| **Processamento** | Ilimitado (tempo é o fator) |
| **Múltiplos arquivos** | Sim, organizados por pasta |
| **Processamento paralelo** | Pode gravar enquanto transcreve |

---

## 💾 Backup e Exportação

```powershell
# Backup completo
Copy-Item -Path "recordings" -Destination "D:\Backup\recordings" -Recurse

# Comprimir
Compress-Archive -Path "recordings" -DestinationPath "backup.zip"

# Exportar individual
xcopy "recordings\meu_arquivo" "D:\Exportar\" /E /I
```

---

## 🔗 Links Úteis

- **Python:** https://www.python.org/downloads/
- **FFmpeg:** https://ffmpeg.org/download.html
- **Whisper Docs:** https://github.com/openai/whisper
- **PyQt6 Docs:** https://www.riverbankcomputing.com/static/Docs/PyQt6/
- **Chocolatey:** https://chocolatey.org/install

---

## 📞 Suporte

Se precisar de ajuda:

1. Verifique **GUIA_INSTALACAO_COMPLETO.md**
2. Consulte a seção **FAQ**
3. Veja **COMECAR_AQUI.md** para visão geral
4. Verifique logs em `logs/` (se houver)

---

**Última atualização:** 4 de Dezembro de 2025  
**Versão:** 2.0
