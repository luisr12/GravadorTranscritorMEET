# 📚 GUIA COMPLETO DE INSTALAÇÃO E USO
## Meeting Recorder - Gravador de Reuniões com Transcrição Offline

---

## 📋 ÍNDICE

1. [Visão Geral](#visão-geral)
2. [Requisitos do Sistema](#requisitos-do-sistema)
3. [Instalação Passo-a-Passo](#instalação-passo-a-passo)
4. [Primeira Execução](#primeira-execução)
5. [Usando a Aplicação](#usando-a-aplicação)
6. [Troubleshooting](#troubleshooting)
7. [Perguntas Frequentes](#perguntas-frequentes)

---

## 🎯 Visão Geral

### O que é Meeting Recorder?

**Meeting Recorder** é um software profissional que permite:

✅ **Gravar áudio de reuniões** em alta qualidade  
✅ **Capturar áudio do seu microfone** e do sistema  
✅ **Transcrever automaticamente** para texto (100% offline)  
✅ **Organizar gravações** por data e título  
✅ **Salvar em múltiplos formatos** (WAV, TXT, JSON)  
✅ **Nenhum custo** - tudo gratuito e privado  

### Vantagens

| Aspecto | Vantagem |
|---------|---------|
| 💰 **Custo** | 100% Gratuito - Sem API paga |
| 🔒 **Privacidade** | Tudo roda localmente no seu PC |
| 🌐 **Internet** | Não precisa durante uso (apenas download inicial) |
| ⚡ **Velocidade** | Transcrição local é instantânea |
| 🎤 **Qualidade** | Suporta áudio estéreo de múltiplas fontes |

---

## 🔧 Requisitos do Sistema

### Mínimo (Recomendado)

#### **Windows**
- Windows 10 ou Windows 11
- Processador: Intel i5 ou AMD equivalente (2.0 GHz+)
- RAM: **4 GB mínimo** (8 GB recomendado)
- Disco: 2 GB livres (para modelo Whisper base)
- Internet: Apenas para download inicial

#### **macOS**
- macOS 10.13 ou superior
- Processador: Intel ou Apple Silicon
- RAM: 4 GB mínimo (8 GB recomendado)
- Disco: 2 GB livres

#### **Linux**
- Ubuntu 18.04+, Debian 10+, Fedora 30+, etc.
- Processador: Qualquer x86_64 moderno
- RAM: 4 GB mínimo
- Disco: 2 GB livres

### Software Requerido

#### **1. Python 3.8+**

Baixar de: https://www.python.org/downloads/

**Passos de Instalação (Windows):**

1. Clique em **"Download Python 3.13"** (ou versão mais recente)
2. Execute o instalador `.exe`
3. **IMPORTANTE:** Marque a opção:
   ```
   ☑ Add Python 3.13 to PATH
   ```
4. Clique **"Instalar Agora"**
5. Aguarde conclusão
6. Clique **"Close"**

**Verificar instalação:**
```powershell
python --version
# Saída esperada: Python 3.13.5
```

#### **2. FFmpeg (Necessário para Transcrição)**

Baixar de: https://ffmpeg.org/download.html

**Opção A: Instalação com Chocolatey (Recomendado)**

Se você tem Chocolatey instalado:
```powershell
# Abrir PowerShell como Administrador
choco install ffmpeg
```

**Opção B: Instalação Manual**

1. Baixar versão compilada de: https://ffmpeg.org/download.html
2. Extrair para uma pasta (ex: `C:\ffmpeg`)
3. Adicionar ao PATH do Windows:
   - Pressione `Win + X` > **"Sistema"**
   - Clique **"Configurações avançadas do sistema"**
   - Clique **"Variáveis de Ambiente"**
   - Em **"Variáveis do sistema"**, encontre **"Path"** e clique **"Editar"**
   - Clique **"Novo"** e adicione: `C:\ffmpeg\bin`
   - Clique **"OK"** em todas as janelas
   - Reinicie o PowerShell

**Verificar instalação:**
```powershell
ffmpeg -version
# Saída esperada: ffmpeg version 6.0 (ou similar)
```

#### **3. Git (Opcional, mas Recomendado)**

Para clonar o repositório ou atualizar o código.

Baixar de: https://git-scm.com/download/win

---

## 🚀 Instalação Passo-a-Passo

### PASSO 1: Preparar o Projeto (5 minutos)

#### **Opção A: Usando Git (Recomendado)**

```powershell
# Abrir PowerShell e ir para pasta desejada
cd Documents

# Clonar o repositório
git clone <url-do-repositorio> Prodjeto
cd Prodjeto
```

#### **Opção B: Usando Arquivo ZIP

1. Baixar o arquivo ZIP do projeto
2. Extrair para: `C:\Users\SeuUsuario\Documentos\Prodjeto`
3. Abrir PowerShell nesta pasta

```powershell
cd "C:\Users\SeuUsuario\Documentos\Prodjeto"
```

### PASSO 2: Criar Ambiente Virtual (2 minutos)

Um **ambiente virtual** isola as dependências do Python do seu sistema.

```powershell
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# No Windows:
venv\Scripts\activate

# Você verá algo como: (venv) C:\Users\...\Prodjeto>
```

**O que é isto?**
- Cria pasta `venv/` com cópia isolada do Python
- Permite instalar dependências sem afetar sistema global
- Essencial para evitar conflitos de versões

### PASSO 3: Instalar Dependências (5-10 minutos)

Com o ambiente virtual ativado:

```powershell
# Atualizar pip para versão mais recente
python -m pip install --upgrade pip

# Instalar todas as dependências do projeto
pip install -r requirements.txt
```

**Dependências instaladas:**
- **PyQt6** - Interface gráfica
- **sounddevice** - Captura de áudio
- **numpy/scipy** - Processamento de áudio
- **openai-whisper** - Transcrição
- **librosa** - Processamento de áudio avançado
- **silero-vad** - Detecção de voz
- **python-dotenv** - Configurações

⏳ **Aguarde 5-10 minutos** enquanto baixa e instala tudo.

**Verificar instalação:**
```powershell
pip list
# Deve exibir todas as bibliotecas instaladas
```

### PASSO 4: Configurar Áudio do Sistema (3 minutos - OPCIONAL)

Para gravar **áudio completo da reunião** (sua voz + participantes):

#### **Windows 10/11:**

1. Clique **ícone de som** (canto inferior direito)
2. Clique **"Configurações de som"** > **"Avançadas"**
3. Role até **"Configurações avançadas"**
4. Clique **"Mais opções de som"**
5. Na aba **"Gravação"**:
   - Clique direito em área vazia
   - Marque: ☑ **"Mostrar dispositivos desativados"**
   - Marque: ☑ **"Mostrar dispositivos desconectados"**
6. Procure por **"Mistura estéreo"** ou **"Stereo Mix"**
7. Clique direito > **"Ativar"**
8. Clique direito > **"Definir como dispositivo padrão"**
9. Clique **"Aplicar"** > **"OK"**

**Verificar se funcionou:**
```powershell
# Ainda com venv ativado
python check_audio_devices.py
```

Procure na saída por: `✓ LOOPBACK/STEREO MIX DETECTADO`

#### **macOS:**

1. Abrir **Audio Midi Setup** (Aplicativos > Utilitários)
2. Clique **"Criar Agregação de Dispositivo"** (+ button)
3. Adicionar: Entrada de áudio + Saída de áudio
4. Definir como entrada padrão

#### **Linux:**

```bash
# Usar PulseAudio para criar loopback
pactl load-module module-loopback latency_msec=10
```

---

## 🎮 Primeira Execução

### PASSO 1: Executar a Aplicação

Com ambiente virtual ativado:

```powershell
python main.py
```

**Primeira vez:**
- Interface gráfica abrirá
- Whisper baixará modelo (pode levar 2-5 minutos)
- Você verá:
  ```
  [INFO] Baixando modelo Whisper 'base'...
  [INFO] Modelo baixado: ~/.cache/whisper/base.pt
  [INFO] Pronto!
  ```

### PASSO 2: Testar Microfone

Na interface:

1. Clique **"Selecionar Dispositivo de Entrada"**
2. Escolha seu microfone
3. Observe o **"Nível de Áudio"** - deve mostrar movimento quando falar
4. Clique **"Testar Áudio"** para fazer uma gravação curta

### PASSO 3: Primeira Gravação de Teste (5 minutos)

1. Clique **"Iniciar Gravação"**
2. Fale algo durante 30 segundos
3. Clique **"Parar Gravação"**
4. Aguarde transcrição (pode levar 1-2 minutos para 30 segundos de áudio)
5. Visualize resultado na aba **"Transcrição"**

---

## 🎯 Usando a Aplicação

### Interface Principal

```
┌─────────────────────────────────────────┐
│ Meeting Recorder v1.0                   │
├─────────────────────────────────────────┤
│ Dispositivos │ Gravação │ Transcrição  │
├─────────────────────────────────────────┤
│                                         │
│  [Selecionar Dispositivo ▼]            │
│  [Nível de Áudio] ████████░░░░░░ -20dB │
│                                         │
│  [▶ Iniciar] [■ Parar] [📂 Abrir Pasta]│
│                                         │
│  Gravando: 00:05:32                     │
│  Status: Gravando...                    │
│                                         │
└─────────────────────────────────────────┘
```

### Abas Principais

#### **1. Aba "Dispositivos"**

- **Selecionar Dispositivo de Entrada**: Escolha entre microfone, stereo mix, etc.
- **Testar Áudio**: Faz gravação curta para verificar níveis
- **Nível de Áudio**: Mostrador visual de intensidade
- **Dispositivos Disponíveis**: Lista todos os dispositivos detectados

#### **2. Aba "Gravação"**

- **Iniciar Gravação**: Começa a gravar (verde)
- **Parar Gravação**: Para a gravação (vermelho)
- **Abrir Pasta**: Abre pasta `./recordings` no explorador
- **Cronômetro**: Mostra tempo decorrido
- **Status**: Exibe o que está acontecendo

#### **3. Aba "Transcrição"**

- **Modelo Whisper**: Escolha tamanho (tiny/base/small/medium/large)
- **Idioma**: Português (pt-BR), Inglês (en), etc.
- **Texto Transcrito**: Mostra resultado da IA
- **Copiar**: Copia texto para clipboard
- **Salvar**: Salva em TXT ou JSON

### Gravando uma Reunião Real

#### **Antes de Iniciar:**

1. ✅ Teste microfone em "Dispositivos"
2. ✅ Verifique nível de áudio (não muito alto, não muito baixo)
3. ✅ Escolha modelo Whisper apropriado:
   - **tiny** (39MB): Rápido, menos preciso
   - **base** (140MB): ⭐ Recomendado - bom equilíbrio
   - **small** (466MB): Mais preciso
   - **medium** (769MB): Muito preciso
   - **large** (2.9GB): Máxima precisão (requer 8GB+ RAM)

#### **Durante a Reunião:**

1. Clique **"Iniciar Gravação"**
2. Aplicação gravará continuamente
3. Monitorar nível de áudio
4. Pode deixar rodando por horas
5. Quando terminar, clique **"Parar Gravação"**

#### **Após a Reunião:**

1. Sistema mostrará tempo total gravado
2. Clique **"Transcrever"**
3. Aguarde processamento:
   - 1 hora de áudio = 20-30 minutos com modelo "base"
   - Pode deixar rodando em background
4. Resultado aparecerá na aba "Transcrição"
5. Clique **"Salvar"** para exportar

### Onde os Arquivos Ficam?

```
Prodjeto/
└── recordings/
    ├── 2025-12-04_10-30-45_Reunião_Semanal/
    │   ├── audio.wav          (arquivo de áudio)
    │   ├── transcript.txt     (transcrição em texto)
    │   ├── transcript.json    (transcrição estruturada)
    │   └── metadata.json      (informações da gravação)
    │
    ├── 2025-12-04_14-15-20_Reunião_Planejamento/
    │   ├── audio.wav
    │   ├── transcript.txt
    │   └── ...
    │
    └── ...
```

Você pode abrir `recordings/` a qualquer momento clicando **"Abrir Pasta"**.

---

## 🐛 Troubleshooting

### Problema: "Python não encontrado"

**Solução:**
1. Reinstale Python de https://www.python.org/downloads/
2. **IMPORTANTE:** Marque **"Add Python to PATH"**
3. Reinicie PowerShell
4. Teste: `python --version`

### Problema: "FFmpeg não encontrado"

**Solução:**
```powershell
# Instalar com Chocolatey (mais fácil)
choco install ffmpeg

# Ou adicionar manualmente ao PATH
# Veja seção "FFmpeg" acima
```

### Problema: "Nenhum áudio gravado"

**Causas:**
- Microfone não selecionado corretamente
- Volume do microfone muito baixo
- Microfone desabilitado no Windows

**Solução:**
1. Teste com: `python check_audio_devices.py`
2. Verifique que seu microfone aparece na lista
3. Teste gravação curta na aba "Dispositivos"
4. Verifique volume do microfone em: Configurações > Som > Volume da entrada

### Problema: "Transcrição muito lenta"

**Causa:** Modelo muito grande para sua RAM

**Solução:**
- Use modelo "base" em vez de "large"
- Aumente RAM disponível (feche programas)
- Processe áudio em chunks (gravações menores)

### Problema: "Transcrição com erros/palavras erradas"

**Causas:**
- Áudio com muito ruído de fundo
- Sotaque regional diferente
- Modelo pequeno demais

**Solução:**
- Use modelo maior (small, medium)
- Melhor microfone ou reduza ruído
- Treine modelo customizado (avançado)

### Problema: "venv não ativa"

**Solução:**
```powershell
# Tente comando alternativo
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
. venv\Scripts\Activate.ps1
```

### Problema: "Erro ao instalar dependências"

**Solução:**
```powershell
# Limpar cache pip
pip cache purge

# Reinstalar com diagnóstico
pip install -r requirements.txt -v

# Se ainda falhar, instalar individualmente
pip install PyQt6==6.7.1
pip install sounddevice==0.4.6
# ... etc
```

---

## ❓ Perguntas Frequentes

### P: Preciso de internet durante o uso?

**R:** Não! Depois de baixar o modelo Whisper (primeira vez), tudo funciona offline. Internet é necessário apenas para:
- Download do Whisper (primeira execução)
- Atualizar dependências (pip install)

### P: Os dados da minha reunião são privados?

**R:** Sim, 100%! Tudo roda localmente no seu PC. Seus dados:
- ✅ Não são enviados para nenhum servidor
- ✅ Não são usados para treinar modelos
- ✅ Ficam apenas no seu computador
- ✅ Você tem controle total

### P: Qual modelo Whisper devo usar?

**R:** 
- **Meetings em português**: Use "base" ou "small"
- **Máxima qualidade**: Use "medium" ou "large"
- **Máxima velocidade**: Use "tiny"
- **Melhor relação custo-benefício**: **"base"** ⭐

### P: Posso usar com múltiplos microfones?

**R:** Sim! A aplicação detecta automaticamente todos os dispositivos de áudio conectados. Você pode:
- Usar microfone USB
- Usar fone Bluetooth
- Combinar microfone + stereo mix
- Alternar durante uso

### P: Quanto espaço em disco é necessário?

**R:**
- Modelo "tiny": 39MB
- Modelo "base": 140MB ⭐
- Modelo "small": 466MB
- Modelo "medium": 769MB
- Modelo "large": 2.9GB

Mais o espaço para gravações (~115MB por hora de áudio)

### P: Posso transcrever em outro idioma?

**R:** Sim! Whisper suporta 99 idiomas. Na aba "Transcrição", escolha:
- pt-BR (Português Brasil)
- pt (Português Genérico)
- en (Inglês)
- es (Espanhol)
- fr (Francês)
- ... e muitos mais!

### P: O quanto tempo leva para transcrever?

**R:** Depende do modelo:
- **1 hora de áudio:**
  - Modelo "tiny": 2-3 minutos
  - Modelo "base": 20-30 minutos ⭐
  - Modelo "small": 30-40 minutos
  - Modelo "medium": 1-1.5 horas
  - Modelo "large": 2-3 horas

### P: Posso usar em reuniões já gravadas?

**R:** Sim! Você pode:
1. Converter arquivo MP3/MP4 para WAV
2. Colocar em pasta `recordings/sua_reuniao/`
3. Abrir em editor de áudio
4. Usar Whisper CLI diretamente

Comando direto:
```powershell
whisper "caminho/arquivo.mp3" --model base --language pt
```

### P: Como faço backup das gravações?

**R:** Simples!

```powershell
# Copiar pasta recordings inteira
Copy-Item -Path "recordings" -Destination "D:\Backup\recordings" -Recurse

# Ou comprimir
Compress-Archive -Path "recordings" -DestinationPath "recordings_backup.zip"
```

### P: Posso editar a transcrição?

**R:** Sim! Arquivos são TXT/JSON - edite com qualquer editor:
- Notepad, VS Code, Word, etc.
- Formato JSON mantém estrutura
- Formato TXT é texto simples

### P: Como criar instalador executável?

**R:** Veja arquivo `CRIAR_INSTALADOR.md` para:
- Compilar `.exe` com PyInstaller
- Criar instalador profissional NSIS
- Distribuir para outros PCs

---

## 📞 Suporte

Se encontrar problemas não listados acima:

1. Verifique arquivo `CRIAR_INSTALADOR.md`
2. Consulte `README.md`
3. Procure em `CHECKLIST_CONCLUSAO.md`
4. Verifique logs em `logs/` (se existir)

---

## ✅ Checklist de Instalação

- [ ] Python 3.8+ instalado e verificado
- [ ] FFmpeg instalado e no PATH
- [ ] Pasta do projeto em local apropriado
- [ ] Ambiente virtual criado (venv)
- [ ] Dependências instaladas (pip install -r requirements.txt)
- [ ] Stereo Mix ativado (opcional, mas recomendado)
- [ ] Primeira execução testada (python main.py)
- [ ] Microfone testado e configurado
- [ ] Gravação de teste realizada
- [ ] Transcrição testada
- [ ] Pronto para usar! 🎉

---

**Última atualização:** 4 de Dezembro de 2025  
**Versão:** 2.0 (Guia Profissional Completo)
