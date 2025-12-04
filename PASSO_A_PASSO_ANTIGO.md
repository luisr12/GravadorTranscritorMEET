# 🚀 GUIA PASSO-A-PASSO - Como Executar o Software

## ⏱️ Tempo Total Estimado: 15-20 minutos

---

## PASSO 1: Preparação Inicial (2-3 minutos)

### 1.1 Verificar Requisitos

**Você precisa ter:**
- ✅ Python 3.8+ instalado
- ✅ Conexão com internet (para API OpenAI)
- ✅ Microfone funcionando
- ✅ Chave da API OpenAI (conta gratuita tem crédito inicial)

**Verificar Python instalado:**

```powershell
# Windows - Abrir PowerShell
python --version

# Deve exibir algo como: Python 3.10.5
```

Se não estiver instalado:
- Baixar em: https://www.python.org/downloads/
- **Importante:** Marcar "Add Python to PATH" durante instalação

### 1.2 Abrir Pasta do Projeto

```powershell
# Windows PowerShell
cd "C:\Users\[SeuUsuario]\OneDrive\Documentos(1)\Prodjeto"

# ou simplesmente navegue pelo Windows Explorer
```

---

## PASSO 4: Configurar a Chave da API (REMOVIDO - Não mais necessário)

✅ **BOA NOTÍCIA:** O software agora usa **transcrição 100% offline** com Whisper local!

Não é necessário:
- ❌ Chave da OpenAI API
- ❌ Conexão com a internet durante a transcrição
- ❌ Pagar por minuto de áudio

O modelo Whisper será baixado automaticamente na primeira execução (~5-10 minutos para o modelo "base").

---

## PASSO 3: Instalar Dependências (5-8 minutos)

```powershell
# Certificar que o pip está atualizado
python -m pip install --upgrade pip

# Instalar todas as dependências
pip install -r requirements.txt
```

⏳ **Aguarde enquanto baixa:** PyQt6, sounddevice, OpenAI, etc.  
Pode levar alguns minutos dependendo da sua conexão.

**Verificar instalação:**
```powershell
pip list | grep -E "PyQt6|sounddevice|openai"
```

---

## PASSO 4: Configurar a Chave da API (3-5 minutos)

### 4.1 Obter Chave OpenAI

1. Ir para: https://platform.openai.com/api-keys
2. Fazer login (ou criar conta)
3. Clicar em "Create new secret key"
4. **Copiar e guardar em local seguro** (não compartilhar!)
5. Copiar a chave (ex: `sk-proj-xxxxxxxxxxxxx`)

### 4.2 Configurar no Arquivo `.env`

1. Abrir arquivo: `.env` (na pasta raiz do projeto)
2. Localizar a linha: `OPENAI_API_KEY=your_api_key_here`
3. Substituir por: `OPENAI_API_KEY=sk-proj-suachaveaqui`
4. Salvar o arquivo

**Exemplo:**
```
OPENAI_API_KEY=sk-proj-1234567890abcdefghijklmnopqrst
SAMPLE_RATE=16000
CHANNELS=1
LANGUAGE=pt
RECORDINGS_DIR=./recordings
```

---

## PASSO 5: Executar a Aplicação (1-2 minutos)

### 5.1 Iniciar a Interface Gráfica

```powershell
# Certificar que venv está ativo (verá "(venv)" no prompt)
python main.py
```

**Você verá:**
- Uma janela aparecer com o título "Meeting Recorder"
- Duas abas: "Gravação" e "Configurações"
- Botões: "Iniciar Gravação", "Parar Gravação", "Exportar"

### 5.2 Se a Janela não Abrir

```powershell
# Verificar se há erros:
python main.py

# Se houver erro, confirme:
# 1. Ambiente virtual está ativado? (venv) no prompt?
# 2. Todas dependências instaladas? pip list
# 3. Chave da API está no .env?
```

---

## PASSO 6: Configurar Aplicação (2-3 minutos)

### 6.1 Abrir Aba "Configurações"

1. Clique na aba **"Configurações"** (parte superior)
2. Você verá uma seção: **"Configurações de Transcrição (Whisper Local)"**

### 6.2 Configurações de Áudio

- **Dispositivo de Entrada:** 
  - Clique no dropdown
  - Selecione seu microfone (ex: "Microphone Array", "Built-in Microphone")
  - ✅ Se não tiver certeza, deixe o padrão

- **Taxa de Amostragem:**
  - Deixar em **16000 Hz** (padrão, bom para fala)

### 6.3 Configurações de Transcrição (Whisper Local)

- **Tamanho do Modelo:**
  - `tiny` (39MB) - ⚡ Mais rápido, menos preciso
  - `base` (140MB) - ✅ **Recomendado** - Bom equilíbrio
  - `small` (466MB) - 📈 Mais preciso
  - `medium` (769MB) - 📊 Muito preciso
  - `large` (2.9GB) - 🎯 Máxima precisão (precisa de 8GB+ RAM)

  **Primeira execução**: Whisper fará download automático do modelo (~5-10 min)

### 6.4 Configurações de Armazenamento

- **Diretório de Gravações:**
  - Deixar como: `./recordings` (padrão)
  - Clique "Procurar..." se quiser pasta diferente

### 6.5 Salvar Configurações

- Clique em **"💾 Salvar Configurações"**
- Verá mensagem: "Configurações salvas com sucesso!"

---

## PASSO 7: Gravar Primeira Reunião (5-10 minutos)

### 7.1 Preparar Gravação

1. Abra a aba **"Gravação"**
2. No campo "Título da Reunião:", escreva: `Teste Inicial`
3. Verifique:
   - ✅ Microfone está ligado
   - ✅ Sem aplicações usando microfone
   - ✅ Volume do microfone adequado

### 7.2 Iniciar Gravação

1. Clique em **"▶ Iniciar Gravação"** (botão verde)
2. Status mudará para **"Gravando..."** (vermelho)
3. O botão "Parar Gravação" ficará habilitado

### 7.3 Gravar Áudio

- **Fale algo simples** por 30 segundos:
  - "Olá, este é um teste de gravação. Estou testando o software de transcrição de reuniões."
- Fale claramente e em volume normal
- A aplicação está capturando

### 7.4 Parar Gravação

1. Clique em **"⏹ Parar Gravação"** (botão vermelho)
2. Status mudará para **"Transcrevendo..."** (azul)
3. ⏳ **Aguarde 1-2 minutos** enquanto a IA transcreve

### 7.5 Resultado

- A transcrição aparecerá na área de texto
- Status mudará para **"Pronto"** (verde)
- Você verá os botões de exportação habilitados

---

## PASSO 8: Salvar e Exportar (2-3 minutos)

### 8.1 Exportar Transcrição

Após a transcrição ficar pronta:

1. Clique em **"💾 Exportar TXT"**
   - Salva em arquivo de texto simples
   - Pode abrir em Bloco de Notas, Word, etc.

2. (Opcional) Clique em **"💾 Exportar JSON"**
   - Salva com informações adicionais (timestamp, idioma, etc)
   - Bom para integração com outros sistemas

### 8.2 Localizar Arquivos

1. Clique em **"📁 Abrir Pasta"**
   - Abrirá Windows Explorer
   - Verá pasta: `2025-12-04_15-30_Teste_Inicial` (data/hora)
   - Dentro:
     - `raw_audio.wav` - Arquivo de áudio original
     - `transcript.txt` - Transcrição em texto
     - `metadata.json` - Informações da reunião

---

## PASSO 9: Próximas Reuniões (5-10 minutos cada)

Agora que tudo está configurado, para próximas reuniões:

### 9.1 Iniciar Aplicação

```powershell
# Abrir PowerShell na pasta do projeto
python main.py
```

### 9.2 Gravar Nova Reunião

1. Aba "Gravação"
2. Digite título: `Sprint Planning - 04 Dez`
3. Clique: **▶ Iniciar Gravação**
4. Grave a reunião normalmente
5. Clique: **⏹ Parar Gravação**
6. Aguarde transcrição
7. Exporte conforme necessário

---

## 🆘 TROUBLESHOOTING RÁPIDO

| Problema | Solução |
|----------|---------|
| "Nenhum módulo Whisper" | `pip install openai-whisper` |
| Sem som sendo gravado | Verificar volume microfone (Windows > Som) |
| Janela não abre | Verificar se (venv) está no prompt; pip list para ver pacotes |
| Erro "sounddevice not found" | `pip install sounddevice` |
| **Primeira execução lenta** | **NORMAL!** Whisper faz download do modelo (~5-10 min para "base") |
| Arquivo salvo em pasta errada | Mudar em Configurações > Diretório de Gravações |
| Transcrição vazia ou ruim | Aumentar volume do microfone; experimentar modelo maior |
| Computador lento durante transcrição | Use modelo "tiny" ou "base" em vez de "medium"/"large" |

---

## 📊 Resumo da Arquitetura

```
main.py (Entrada)
    ↓
ui/main_window.py (Interface PyQt6)
    ↓
src/meeting_recorder.py (Orquestrador)
    ├── src/audio_recorder.py (Captura)
    ├── src/stt_manager.py (Transcrição via OpenAI)
    ├── src/audio_file_manager.py (Salva arquivos)
    ├── src/config_manager.py (Configurações)
    └── src/audio_device_manager.py (Detecta microfones)
```

---

## ✅ Checklist de Sucesso

- [ ] Python 3.8+ instalado
- [ ] Ambiente virtual criado e ativado: `(venv)`
- [ ] Dependências instaladas: `pip install -r requirements.txt`
- [ ] Arquivo `.env` configurado com chave API
- [ ] Aplicação abre: `python main.py`
- [ ] Dispositivo de áudio selecionado
- [ ] Primeira gravação de teste concluída
- [ ] Transcrição salva em TXT

---

## 🎯 Próximos Passos

Agora que o software está rodando:

1. **Usar em Reuniões Reais:**
   - Use para gravar reuniões de trabalho
   - As transcrições servem como ata

2. **Personalizar Idioma:**
   - Configurações > Selecionar idioma
   - Suporta: Português, Inglês, Espanhol, Francês, etc

3. **Integrar com Sistema:**
   - Criar atalho na Área de Trabalho
   - Adicionar à inicialização automática

4. **Otimizações:**
   - Para reuniões longas, use dispositivos com melhor captação
   - Mantenha pasta recordings limpa

5. **Explorar Código:**
   - Verificar `src/` para entender arquitetura
   - Customizar conforme necessário

---

**Parabéns! Seu software de gravação de reuniões está pronto! 🎉**

Para questões técnicas, verifique o `README.md` completo.

Última atualização: Dezembro 2025
