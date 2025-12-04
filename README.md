# Meeting Recorder - Gravador de Reuniões com Transcrição Offline

Um software profissional para capturar, gravar e transcrever reuniões **100% offline** usando Python e Whisper local.

## 📋 Características

✅ **Gravação de Áudio em Tempo Real** - Captura áudio do microfone com qualidade profissional  
✅ **Captura de Áudio do Sistema** - Grava também o áudio que sai pelos alto-falantes (com Stereo Mix)  
✅ **Transcrição Offline** - Usa Whisper local (sem API da OpenAI, sem custos)  
✅ **Completamente Gratuito** - Nenhum custo por minuto de áudio transcrito  
✅ **Interface Gráfica Intuitiva** - UI moderna em PyQt6  
✅ **Gerenciamento de Configurações** - Escolha tamanho do modelo Whisper  
✅ **Organização Automática** - Estrutura de pastas por reunião/data  
✅ **Múltiplos Formatos de Exportação** - Salve em TXT, JSON e WAV  
✅ **Código Profissional** - Arquitetura limpa com boas práticas Python

## 🔧 Requisitos de Instalação

### 1. **Python**
- **Versão mínima:** Python 3.8
- **Versão recomendada:** Python 3.10 ou superior
- [Baixar Python](https://www.python.org/downloads/)

### 2. **Dependências do Sistema**

#### Windows
```powershell
# FFmpeg (necessário para Whisper)
choco install ffmpeg
# ou instalar manualmente de: https://ffmpeg.org/download.html
```

#### macOS
```bash
# Usando Homebrew
brew install python3 ffmpeg
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get install python3 python3-pip ffmpeg
```

### 3. **Nenhuma chave de API necessária!**
✅ Tudo roda localmente no seu computador  
✅ Sem dependência de serviços em nuvem  
✅ Privacidade garantida

## 📦 Passo-a-Passo de Instalação

### Passo 1: Clonar/Preparar o Projeto

```powershell
# Windows
cd C:\Users\SeuUsuario\OneDrive\Documentos\Prodjeto

# macOS/Linux
cd ~/Documentos/Prodjeto
```

### Passo 2: Criar Ambiente Virtual

```powershell
# Windows
python -m venv venv
venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Passo 3: Instalar Dependências

```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

### Passo 4: Configurar Variáveis de Ambiente

```powershell
# Windows - Copiar arquivo de exemplo
Copy-Item .env.example .env

# macOS/Linux
cp .env.example .env
```

**Editar o arquivo `.env` (opcional - padrões já estão OK):**
```
STT_MODEL_NAME=base
```

Modelos disponíveis:
- `tiny` (39MB) - Muito rápido, menos preciso
- `base` (140MB) - **Recomendado** - Bom equilíbrio speed/accuracy
- `small` (466MB) - Mais preciso
- `medium` (769MB) - Muito preciso
- `large` (2.9GB) - Máxima precisão (requer 8GB+ RAM)

## 🚀 Como Executar o Software

### Método 1: Linha de Comando (Recomendado)

```powershell
# Windows - Com ambiente virtual ativado
python main.py

# macOS/Linux
python3 main.py
```

### Método 2: Atalho (Windows)

Criar arquivo `iniciar.bat`:
```batch
@echo off
call venv\Scripts\activate.bat
python main.py
pause
```

E duplo-clique no arquivo.

### Método 3: Script de Inicialização (macOS/Linux)

Criar arquivo `iniciar.sh`:
```bash
#!/bin/bash
source venv/bin/activate
python3 main.py
```

Dar permissão e executar:
```bash
chmod +x iniciar.sh
./iniciar.sh
```

## 💻 Usando a Aplicação

### Primeira Execução

1. **Abrir Interface Principal**
   - A janela principal irá carregar
   - Você verá abas: "Gravação" e "Configurações"

2. **Configurar Aplicação (Aba: Configurações)** - PRIMEIRA VEZ APENAS
   - ✅ Selecione o dispositivo de áudio correto
   - ✅ Escolha tamanho do modelo Whisper (padrão: "base")
   - ✅ Clique em "Salvar Configurações"
   
   **⚠️ Primeira vez:** Whisper fará download do modelo (~5-15 min para "base", depende da internet)

3. **Próximas vezes:** Modelo já está em cache, inicia instantaneamente!

### Gravando uma Reunião

1. **Aba: Gravação**
   - Digite título da reunião (ex: "Sprint Planning")
   - Clique em **▶ Iniciar Gravação**
   - O status mudará para "Gravando..." (vermelho)

2. **Durante a Reunião**
   - Fale normalmente no microfone
   - O software está capturando o áudio
   - Você pode ver o status em tempo real

3. **Finalizar Gravação**
   - Clique em **⏹ Parar Gravação**
   - Aguarde enquanto a transcrição é processada (velocidade depende da duração e do modelo)
   - O status mudará para "Pronto" quando concluir

4. **Revisar e Exportar**
   - A transcrição aparecerá na área de texto
   - Clique em **💾 Exportar TXT** para salvar em texto
   - Clique em **💾 Exportar JSON** para salvar com metadados
   - Clique em **📁 Abrir Pasta** para localizar arquivos

## 📂 Estrutura de Pastas

O software organiza suas gravações assim:

```
Prodjeto/
├── main.py                          # Arquivo principal
├── requirements.txt                 # Dependências
├── .env                            # Variáveis de ambiente
├── src/                            # Código principal
│   ├── audio_device_manager.py     # Gerenciador de dispositivos
│   ├── audio_recorder.py           # Gravador de áudio
│   ├── audio_file_manager.py       # Gerenciador de arquivos
│   ├── stt_manager.py              # Transcrição (STT)
│   ├── config_manager.py           # Configurações
│   └── meeting_recorder.py         # Orquestrador principal
├── ui/                             # Interface gráfica
│   └── main_window.py              # Janela principal PyQt6
├── config/                         # Arquivos de configuração
│   └── settings.json               # Configurações padrão
├── recordings/                     # Gravações (criado automaticamente)
│   ├── 2025-12-04_15-30_Sprint_Planning/
│   │   ├── raw_audio.wav          # Áudio original
│   │   ├── transcript.txt         # Transcrição em texto
│   │   ├── transcript.json        # Transcrição com metadados
│   │   └── metadata.json          # Informações da reunião
│   └── 2025-12-04_16-45_Daily/
│       └── ...
├── tests/                          # Testes unitários
└── docs/                          # Documentação
```

## ⚙️ Configurações Avançadas

### Editar `config/settings.json`

```json
{
  "audio": {
    "sample_rate": 16000,    # Hz (16000 = qualidade conversação)
    "channels": 1,           # 1 = mono
    "chunk_size": 1024,      # Tamanho do buffer
    "device_id": null        # ID do dispositivo (null = padrão)
  },
  "stt": {
    "provider": "local-whisper",  # Transcrição offline
    "language": "pt",             # Código do idioma
    "model_name": "base"          # Modelo: tiny, base, small, medium, large
  },
  "storage": {
    "base_dir": "./recordings",
    "transcript_format": "txt"     # "txt" ou "json"
  }
}
```

### Listar Dispositivos de Áudio

```powershell
python -c "
from src.audio_device_manager import AudioDeviceManager
manager = AudioDeviceManager()
print(manager.list_devices_info())
"
```

## 🧪 Executar Testes

```powershell
# Instalar pytest
pip install pytest

# Executar todos os testes
pytest tests/

# Executar teste específico
pytest tests/test_core.py::TestConfigManager -v
```

## 📚 Recursos Adicionais

- [Documentação OpenAI Whisper](https://platform.openai.com/docs/guides/speech-to-text)
- [PyQt6 Documentation](https://www.riverbankcomputing.com/static/Docs/PyQt6/)
- [Sounddevice Python](https://python-sounddevice.readthedocs.io/)
- [Leis sobre Gravação de Áudio](https://www.privacyshield.gov/)

## 🤝 Contribuições

Para contribuir com melhorias:
1. Faça fork do projeto
2. Crie branch para sua feature (`git checkout -b feature/Nova-Feature`)
3. Commit suas mudanças (`git commit -m 'Adiciona Nova-Feature'`)
4. Push para a branch (`git push origin feature/Nova-Feature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto é fornecido como está para uso pessoal e educacional.

## ✉️ Suporte

Para dúvidas ou problemas:
- Verifique a seção "Resolução de Problemas"
- Consulte os logs da aplicação
- Verifique a documentação do projeto

---

**Desenvolvido com ❤️ em Python**

Versão: 2.0.0 (Offline com Whisper Local)  
Última atualização: Dezembro 2025
