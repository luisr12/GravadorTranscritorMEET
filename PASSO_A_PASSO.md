# 🚀 GUIA PASSO-A-PASSO - Como Executar o Software

## ⏱️ Tempo Total Estimado: 20-30 minutos (primeira vez)

---

## PASSO 1: Preparação Inicial (2-3 minutos)

### 1.1 Verificar Requisitos

**Você precisa ter:**
- ✅ Python 3.8+ instalado
- ✅ Windows 10/11 com FFmpeg
- ✅ Microfone funcionando
- ✅ Stereo Mix ativado (OPCIONAL - para capturar áudio do sistema)
- ❌ **NÃO precisa:** Chave da API OpenAI (tudo é offline!)

**Verificar Python instalado:**

```powershell
python --version
# Deve exibir algo como: Python 3.10.5
```

Se não estiver instalado:
- Baixar em: https://www.python.org/downloads/
- **Importante:** Marcar "Add Python to PATH" durante instalação

### 1.2 Verificar FFmpeg (Necessário para Transcrição)

FFmpeg já deve estar instalado em `C:\ffmpeg-master-latest-win64-gpl\bin\`

Para verificar:
```powershell
ffmpeg -version
```

Se não encontrar, não se preocupe - a aplicação iniciará normalmente (FFmpeg é usado apenas na transcrição).

### 1.3 Ativar Stereo Mix (Recomendado para Capturar Áudio Completo)

Para gravar áudio completo (sua voz + todos os participantes da reunião):

1. **Clique com botão direito** no ícone de som (canto inferior direito)
2. Selecione **"Abrir Configurações de Som"**
3. Vá em **"Gravação Avançada"**
4. Na aba **"Gravação"**:
   - Clique direito > **"Mostrar dispositivos desativados"**
   - Procure por **"Mixagem estéreo"** ou **"Stereo Mix"**
   - Clique direito > **"Ativar"**
5. Clique **"Aplicar"** e **"OK"**
6. **Reinicie a aplicação**

**Verifique se funcionou:**
- Abra PowerShell na pasta do projeto
- Execute: `python check_audio_devices.py`
- Procure por: `✅ LOOPBACK/STEREO MIX DETECTADO`

### 1.4 Abrir Pasta do Projeto

```powershell
# Windows PowerShell
cd "C:\Users\Luis Ricardo\OneDrive\Documentos(1)\Prodjeto"
```

---

## PASSO 2: Transcrição 100% Offline (Não Requer API)

✅ **BOA NOTÍCIA:** O software usa **Whisper offline local!**

Não é necessário:
- ❌ Chave da OpenAI API
- ❌ Conexão com a internet durante a transcrição
- ❌ Pagar por minuto de áudio

O modelo Whisper será **baixado automaticamente** na primeira execução:
- Modelo "tiny": 39MB - ~30 segundos para baixar
- Modelo "base": 140MB - ~1 minuto para baixar
- Modelos maiores: até 5 minutos para baixar

✅ **Economia:** Se você gastaria $20-30/mês em API, agora é **100% grátis!**

---

## PASSO 3: Instalar Dependências (3-5 minutos)

```powershell
# Certificar que o pip está atualizado
python -m pip install --upgrade pip

# Instalar todas as dependências
pip install -r requirements.txt
```

⏳ **Aguarde enquanto baixa:** PyQt6, sounddevice, openai-whisper, etc.  
Pode levar 2-3 minutos dependendo da sua internet.

**Verificar instalação:**
```powershell
pip list | grep -E "PyQt6|sounddevice|openai-whisper"
```

Você deve ver:
- ✅ `openai-whisper` (o núcleo de transcrição)
- ✅ `PyQt6` (interface gráfica)
- ✅ `sounddevice` (captura de áudio)

---

## PASSO 4: Executar a Aplicação (1-2 minutos)

### 4.1 Iniciar a Interface Gráfica

```powershell
# Certificar que está na pasta correta
cd "C:\Users\Luis Ricardo\OneDrive\Documentos(1)\Prodjeto"

# Iniciar a aplicação
python main.py
```

**Você verá:**
- Uma janela aparecer com o título "Meeting Recorder - Gravador de Reuniões"
- Duas abas: "Gravação" e "Configurações"
- Mensagem informando se Stereo Mix está ativado

### 4.2 Se a Janela não Abrir

```powershell
# Verificar se há erros:
python main.py

# Erros comuns e soluções:
# "No module named PyQt6" → pip install PyQt6
# "No module named sounddevice" → pip install sounddevice
# "No module named whisper" → pip install openai-whisper
```

---

## PASSO 5: Configurar Aplicação (2-3 minutos)

### 5.1 Abrir Aba "Configurações"

1. Clique na aba **"Configurações"** (parte superior)
2. Você verá várias seções de configuração

### 5.2 Configurações de Áudio

- **Dispositivo de Entrada:** 
  - Deve mostrar seu microfone (ex: "Grupo de microfones", "Microfone")
  - ✅ Deixe o padrão se não tiver certeza

### 5.3 Status de Áudio do Sistema

Você verá uma das mensagens:

**✅ Verde (Stereo Mix Ativado):**
```
✅ Captura de áudio do sistema ativada
   Gravará: Microfone + Mixagem estéreo
```

**⚠️ Laranja (Stereo Mix Não Encontrado):**
```
⚠️ Nenhum dispositivo de loopback encontrado
   Será gravado apenas áudio do microfone
```

Se vir a mensagem laranja, ative Stereo Mix seguindo a seção 1.3 acima.

### 5.4 Configurações do Modelo Whisper

- **Selecione o Modelo:**
  - `tiny` (39MB) - ⚡ Rápido, menos preciso
  - `base` (140MB) - ✅ **Recomendado** - Melhor custo-benefício
  - `small` (466MB) - 📈 Mais preciso
  - `medium` (769MB) - 📊 Muito preciso
  - `large` (2.9GB) - 🎯 Máxima precisão (lento, precisa 8GB+ RAM)

  **Primeira execução**: Whisper fará download automático (~30 seg a 5 min conforme modelo)

### 5.5 Configurações de Armazenamento

- **Diretório de Gravações:**
  - Deixar como: `./recordings` (padrão)
  - Clique "Procurar..." se quiser pasta diferente

### 5.6 Salvar Configurações

- Clique em **"💾 Salvar Configurações"**
- Você verá confirmação no arquivo `config/settings.json`

---

## PASSO 6: Gravar Primeira Reunião (5-10 minutos)

### 6.1 Preparar Gravação

1. Abra a aba **"Gravação"**
2. No campo "Título da Reunião:", escreva: `Teste Inicial`
3. Verifique:
   - ✅ Microfone está ligado
   - ✅ Sem aplicações usando microfone
   - ✅ Volume do microfone adequado

### 6.2 Iniciar Gravação

1. Clique em **"▶ Iniciar Gravação"** (botão verde)
2. Status mudará para **"Gravando..."** (vermelho)
3. O botão "Parar Gravação" ficará habilitado

### 6.3 Gravar Áudio

- **Fale algo simples** por 20-30 segundos:
  - "Olá, este é um teste de gravação. Estou testando o software Meeting Recorder. A transcrição é feita localmente usando Whisper."
- Fale claramente e em volume normal
- Se ativou Stereo Mix: abra um vídeo no YouTube para testar captura de áudio do sistema

### 6.4 Parar Gravação

1. Clique em **"⏹ Parar Gravação"** (botão vermelho)
2. Status mudará para **"Transcrevendo..."** (azul)
3. ⏳ **Aguarde enquanto transcreve:**
   - Modelo "tiny": ~30 segundos
   - Modelo "base": ~1-2 minutos
   - Modelos maiores: 3-10 minutos

### 6.5 Resultado

- A transcrição aparecerá na área de texto (em português)
- Status mudará para **"Pronto"** (verde)
- Você verá os botões de exportação habilitados

---

## PASSO 7: Salvar e Exportar (2-3 minutos)

### 7.1 Exportar Transcrição

Após a transcrição ficar pronta:

1. Clique em **"💾 Exportar TXT"**
   - Salva transcrição em arquivo texto puro (.txt)
   - Pode abrir em Bloco de Notas, Word, Google Docs, etc.
   - Pronto para compartilhar ou editar

2. (Opcional) Clique em **"💾 Exportar JSON"**
   - Salva com metadados: timestamp, modelo, idioma, confiança
   - Bom para integração com sistemas (CRM, BI, etc)

### 7.2 Localizar Arquivos

1. Clique em **"📁 Abrir Pasta"**
   - Abrirá Windows Explorer com a pasta da reunião
   - Verá pasta com nome: `2025-12-04_15-30_Teste_Inicial` (data e hora)
   - Arquivos gerados:
     - `raw_audio.wav` - Áudio original em WAV
     - `transcript.txt` - Transcrição em português (texto puro)
     - `transcript.json` - Transcrição com metadados (JSON)
     - `metadata.json` - Informações: duração, modelo usado, data, etc.

---

## PASSO 8: Próximas Reuniões (5-10 minutos cada)

Agora que tudo está configurado, para próximas reuniões:

### 8.1 Iniciar Aplicação

```powershell
# Na pasta do projeto
python main.py
```

### 8.2 Gravar Nova Reunião (Fluxo Rápido)

1. Aba "Gravação"
2. Digite o título (ex: `Sprint Planning - 05 Dez`)
3. Clique: **▶ Iniciar Gravação**
4. Grave a reunião normalmente
5. Clique: **⏹ Parar Gravação**
6. Aguarde transcrição automática (depende do modelo)
7. Exporte conforme necessário (TXT ou JSON)

---

## 🆘 TROUBLESHOOTING RÁPIDO

| Problema | Solução |
|----------|---------|
| **"Stereo Mix não detectado"** | Execute `python check_audio_devices.py` para ver dispositivos; ative Stereo Mix em Configurações > Som do Windows |
| **Transcrição em inglês?** | Vá em Configurações, selecione "Portuguese" no modelo Whisper |
| "Nenhum módulo Whisper" | `pip install openai-whisper` |
| "Nenhum módulo PyQt6" | `pip install PyQt6` |
| "Nenhum módulo sounddevice" | `pip install sounddevice` |
| Sem som sendo gravado | Verificar: volume do microfone (Windows > Som), permissões de áudio |
| Janela não abre | Verificar: `pip list`, tentar `python -m PyQt6` |
| **Primeira execução lenta** | **NORMAL!** Whisper faz download do modelo (~30 seg a 5 min) |
| Arquivo salvo em pasta errada | Ir em Configurações > Diretório de Gravações |
| Transcrição muito ruim | Aumentar volume do microfone; experimentar modelo "small" ou "base" |
| Computador muito lento | Use modelo "tiny" ou "base"; feche outras aplicações durante transcrição |
| "FFmpeg not found" | FFmpeg já deve estar instalado; se não, execute `python main.py` normalmente |
| Stereo Mix lista aparece vazia | Seu driver de áudio pode não suportar; continue usando apenas microfone |

---

## 📊 Resumo da Arquitetura

```
main.py (Entrada)
    ↓
ui/main_window.py (Interface PyQt6)
    ↓
src/meeting_recorder.py (Orquestrador)
    ├── src/audio_recorder.py (Captura de microfone + Stereo Mix)
    ├── src/stt_manager.py (Transcrição com Whisper OFFLINE)
    ├── src/audio_file_manager.py (Salva áudio + transcrição)
    ├── src/config_manager.py (Carrega configurações)
    └── src/audio_device_manager.py (Detecta Microfone + Loopback)
```

---

## ✅ Checklist de Sucesso

- [ ] Python 3.8+ instalado
- [ ] FFmpeg instalado (em `C:\ffmpeg-master-latest-win64-gpl\bin`)
- [ ] Dependências instaladas: `pip install -r requirements.txt`
- [ ] Stereo Mix ativado em Windows (OPCIONAL mas recomendado)
- [ ] Aplicação abre: `python main.py`
- [ ] Interface mostra status de Stereo Mix (✅ ou ⚠️)
- [ ] Primeira gravação de teste concluída (30 segundos)
- [ ] Transcrição apareceu (em português)
- [ ] Arquivo salvo em `recordings/` com data e hora

---

## 🎯 Próximos Passos

Agora que o software está rodando:

1. **Gravar Reuniões Reais:**
   - Use em reuniões de trabalho (Teams, Zoom, Google Meet)
   - Transcrições automáticas servem como ata
   - Melhor para equipes distribuídas

2. **Otimizar Capturas:**
   - Teste Stereo Mix para capturar todos os participantes
   - Use modelo "small" para melhor precisão
   - Verifique volume do microfone antes

3. **Organizar Arquivos:**
   - Cada reunião fica em pasta com data/hora
   - Transcrições em TXT são fáceis de compartilhar
   - JSONs têm metadados para integração

4. **Explorar Recursos Avançados:**
   - Mudar idioma para português/inglês
   - Testar diferentes tamanhos de modelo Whisper
   - Usar modelo "base" para melhor equilíbrio

5. **Integrar com Sistema:**
   - Criar atalho na Área de Trabalho: `python main.py`
   - Adicionar à inicialização automática (opcional)
   - Backup automático de transcrições

6. **Explorar o Código:**
   - Verificar `src/` para entender o fluxo
   - Customizar conforme necessário
   - Contribuir com melhorias!

---

## 💡 Dicas Importantes

✅ **Primeira execução é lenta?** NORMAL - Whisper faz download do modelo  
✅ **Transcrição em inglês?** Mude para português nas configurações  
✅ **Áudio ruim?** Aumente volume do microfone; use modelo maior  
✅ **Computador muito lento?** Use modelo "tiny" ou "base"  
✅ **Quer mais funcionários?** Cada um executa `python main.py` localmente  

---

## 🎉 Parabéns! Seu software de gravação de reuniões está pronto!

**Economizou muito em APIs - agora tudo é GRÁTIS e OFFLINE!**

Para questões técnicas, verifique:
- `README.md` - Visão geral completa
- `CAPTURA_AUDIO_SISTEMA.md` - Configurar Stereo Mix em detalhes
- `check_audio_devices.py` - Script para diagnosticar dispositivos de áudio

---

Última atualização: Dezembro 2025 ✅
