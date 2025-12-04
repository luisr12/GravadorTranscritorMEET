# 📋 REQUISITOS DE INSTALAÇÃO - Meeting Recorder

## Resumo Executivo

| Item | Requisito | Verificar |
|------|-----------|----------|
| **Idioma** | Português/Inglês | ✅ Suportado |
| **Sistema** | Windows 7+, macOS 10.13+, Linux (Ubuntu 18.04+) | ✅ Cross-platform |
| **Python** | 3.8 a 3.11+ | `python --version` |
| **RAM** | Mínimo 4GB (recomendado 8GB) | Verificar System |
| **Armazenamento** | 500MB para app + espaço para gravações | `dir C:\` |
| **Internet** | Necessária (para API OpenAI) | ✅ Teste conexão |
| **Microfone** | Qualquer microfone USB ou built-in | ✅ Testar em Som |

---

## REQUISITOS DETALHADOS

### 1. SISTEMA OPERACIONAL

#### Windows
- **Versão:** Windows 7, 8, 10 ou 11
- **Arquitetura:** 32 bits ou 64 bits (64 bits recomendado)
- **Verificar versão:**
  ```powershell
  [System.Environment]::OSVersion
  ```

#### macOS
- **Versão:** 10.13 (High Sierra) ou superior
- **Arquitectura:** Intel ou Apple Silicon (M1/M2)
- **Verificar:** System Preferences > About This Mac

#### Linux
- **Distribuição testada:** Ubuntu 18.04, Debian 10+
- **Verificar:**
  ```bash
  lsb_release -a
  ```

---

### 2. PYTHON

#### Instalação

**Windows:**
1. Baixar em: https://www.python.org/downloads/
2. Executar instalador
3. ✅ **Marcar:** "Add Python to PATH"
4. Escolher: "Install now" ou "Customize installation"

**macOS:**
```bash
brew install python3
# ou
# Baixar de https://www.python.org/downloads/
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv
```

#### Verificar Versão Instalada

```powershell
python --version
# ou
python3 --version

# Deve exibir: Python 3.8.x, 3.9.x, 3.10.x, 3.11.x ou superior
```

#### Versões Testadas
- ✅ Python 3.8 (suportada)
- ✅ Python 3.9 (suportada)
- ✅ Python 3.10 (suportada, recomendada)
- ✅ Python 3.11 (suportada)
- ⚠️ Python 3.12+ (pode haver problemas com algumas bibliotecas)

---

### 3. DEPENDÊNCIAS DO SISTEMA

#### Windows

**FFmpeg (Opcional)**
```powershell
# Via Chocolatey
choco install ffmpeg

# Ou manual: https://ffmpeg.org/download.html
```

**PortAudio (automático com sounddevice)**

**Verificar Instalação:**
```powershell
ffmpeg -version
```

#### macOS

```bash
# Via Homebrew
brew install ffmpeg portaudio

# Verificar
ffmpeg -version
```

#### Linux (Ubuntu/Debian)

```bash
sudo apt-get install -y \
    ffmpeg \
    portaudio19-dev \
    python3-dev \
    libsndfile1

# Verificar
ffmpeg -version
apt list --installed | grep portaudio
```

---

### 4. HARDWARE

#### Processador
- **Mínimo:** Intel i5 2ª Geração ou equivalente
- **Recomendado:** Intel i7 / AMD Ryzen 5 ou superior
- **Para processamento local:** i7 com 6+ cores

#### Memória RAM
- **Mínimo:** 4 GB
- **Recomendado:** 8 GB
- **Para multitarefa:** 16 GB

#### Armazenamento
- **Espaço para app:** 500 MB
- **Espaço para gravações:** 1-2 GB por hora de áudio
  - Exemplo: 1 hora de áudio ≈ 1 GB

#### Dispositivo de Áudio
- Microfone USB ou built-in
- Conexão de áudio funcionando
- Drivers de áudio atualizados

**Testar Microfone:**
```powershell
# Windows - Configurações > Som
# Verificar nível de entrada do microfone

# PowerShell
python -c "
import sounddevice as sd
print(sd.query_devices())
"
```

---

### 5. CONECTIVIDADE

#### Internet
- **Requerida:** Sim (para API OpenAI)
- **Largura de banda:** 1 Mbps mínimo
- **Conexão:** Estável (WiFi ou Ethernet)

#### Testes de Conexão

```powershell
# Testar conexão com OpenAI
python -c "
import socket
socket.create_connection(('api.openai.com', 443))
print('Conexão OK')
"
```

---

### 6. CREDENCIAIS E APIS

#### OpenAI API Key
- **Necessária:** Sim (obrigatória)
- **Custo:** ~$0.006 por minuto de áudio
- **Criação:**
  1. Ir para: https://platform.openai.com
  2. Fazer login / Criar conta
  3. Verificar créditos iniciais (teste grátis)
  4. Ir para: API Keys
  5. "Create new secret key"
  6. Copiar e guardar

**Verificar Saldo:**
```
https://platform.openai.com/account/billing/overview
```

---

### 7. DEPENDÊNCIAS PYTHON

#### Versões Específicas

```
PyQt6==6.7.1              # Interface gráfica
sounddevice==0.4.6        # Captura de áudio
numpy==1.26.2             # Processamento numérico
scipy==1.11.4             # Processamento de sinal
openai==1.3.7             # API OpenAI
python-dotenv==1.0.0      # Variáveis de ambiente
soundfile==0.12.1         # Gravação de áudio
librosa==0.10.0           # Análise de áudio
webrtcvad==2.0.10         # Detecção de voz
```

#### Instalação

```powershell
pip install -r requirements.txt

# Verificar instalação
pip list
```

---

### 8. VARIÁVEIS DE AMBIENTE

#### Arquivo `.env`

```
OPENAI_API_KEY=sk-seu-token-aqui
SAMPLE_RATE=16000
CHANNELS=1
LANGUAGE=pt
RECORDINGS_DIR=./recordings
```

#### Configuração no Windows

```powershell
# Criar arquivo .env
"OPENAI_API_KEY=sk-xxxx" | Out-File .env

# Editar com notepad
notepad .env
```

---

### 9. CHECKLIST DE INSTALAÇÃO

**Antes de usar o software:**

```
[ ] Python 3.8+ instalado e no PATH
[ ] pip --version retorna versão Python
[ ] python -m venv venv funciona
[ ] Arquivo requirements.txt presente
[ ] Arquivo .env configurado com API key
[ ] Microfone testado e funcionando
[ ] Conexão com internet estável
[ ] Espaço em disco para gravações
[ ] Windows/macOS/Linux atualizado
```

---

### 10. VERIFICAÇÃO COMPLETA DE AMBIENTE

Script para verificar tudo:

```powershell
# Windows PowerShell - Salvar como "verificar.ps1"

Write-Host "=== VERIFICAÇÃO DE REQUISITOS ===" -ForegroundColor Green

# Python
Write-Host "`nVerificando Python..."
try {
    $version = python --version
    Write-Host "✅ Python: $version"
} catch {
    Write-Host "❌ Python não encontrado"
}

# pip
Write-Host "`nVerificando pip..."
try {
    pip --version
    Write-Host "✅ pip instalado"
} catch {
    Write-Host "❌ pip não encontrado"
}

# Dependências Python
Write-Host "`nVerificando dependências..."
$packages = "PyQt6", "sounddevice", "openai", "python-dotenv", "soundfile"
foreach ($pkg in $packages) {
    try {
        python -c "import ${pkg.replace('-', '_')}" 2>$null
        Write-Host "✅ $pkg"
    } catch {
        Write-Host "❌ $pkg (execute: pip install $pkg)"
    }
}

# .env
Write-Host "`nVerificando .env..."
if (Test-Path ".env") {
    Write-Host "✅ Arquivo .env encontrado"
} else {
    Write-Host "❌ Arquivo .env não encontrado (copiar .env.example para .env)"
}

# API Key
Write-Host "`nVerificando API Key..."
$env_content = Get-Content .env 2>$null
if ($env_content -match "OPENAI_API_KEY=sk-") {
    Write-Host "✅ API Key parece configurada"
} else {
    Write-Host "❌ API Key não configurada corretamente"
}

Write-Host "`n=== FIM DA VERIFICAÇÃO ===" -ForegroundColor Green
```

Executar:
```powershell
powershell -ExecutionPolicy Bypass -File verificar.ps1
```

---

### 11. SOLUÇÃO DE PROBLEMAS

#### Python não é reconhecido

```powershell
# Adicionar Python ao PATH manualmente:
# 1. Windows > Variáveis de Ambiente
# 2. Editar PATH
# 3. Adicionar: C:\Users\[Usuario]\AppData\Local\Programs\Python\Python310
```

#### Módulos não encontrados

```powershell
# Garantir que venv está ativado:
venv\Scripts\Activate.ps1

# Reinstalar dependências:
pip install --upgrade pip
pip install -r requirements.txt
```

#### Permissão negada (macOS/Linux)

```bash
sudo pip install -r requirements.txt
# ou melhor:
python3 -m pip install --user -r requirements.txt
```

---

### 12. SUPORTE A IDIOMAS

| Idioma | Código | Suporte |
|--------|--------|---------|
| Português (BR) | pt | ✅ Total |
| Português (PT) | pt-PT | ✅ Total |
| Inglês | en | ✅ Total |
| Espanhol | es | ✅ Total |
| Francês | fr | ✅ Total |
| Alemão | de | ✅ Total |
| Japonês | ja | ✅ Total |
| Chinês | zh | ✅ Total |

Configurar no `.env`:
```
LANGUAGE=pt
```

---

### 13. COMPATIBILIDADE COM PLATAFORMAS

#### Windows 10/11
- ✅ Suportado completamente
- Recomendado para novos usuários

#### macOS
- ✅ Intel (10.13+)
- ✅ Apple Silicon M1/M2 (com Rosetta 2)

#### Linux
- ✅ Ubuntu 18.04 LTS+
- ✅ Debian 10+
- ✅ Fedora 30+
- ⚠️ Pode requerer dependências do sistema

---

## INSTALAÇÃO RÁPIDA (TL;DR)

```powershell
# 1. Python 3.10+ instalado
python --version

# 2. Criar ambiente
python -m venv venv
venv\Scripts\Activate.ps1

# 3. Instalar
pip install -r requirements.txt

# 4. Configurar
# Editar .env com sua API Key

# 5. Rodar
python main.py
```

---

**Revisado em:** Dezembro 2025  
**Versão:** 1.0.0  
**Última atualização:** 2025-12-04
