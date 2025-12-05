# ⚡ INÍCIO RÁPIDO - Meeting Recorder

**⏱️ Tempo Total: 5-10 minutos** (se Python + FFmpeg já instalados)

---

## 🎯 VERSÃO RESUMIDA

### 1️⃣ Python e FFmpeg

#### **Verificar se Python está instalado:**
```powershell
python --version
```

Se não estiver: https://www.python.org/downloads/
- Marque: ☑ "Add Python to PATH"

#### **Verificar FFmpeg:**
```powershell
ffmpeg -version
```

Se não estiver:
```powershell
choco install ffmpeg
```

### 2️⃣ Abrir PowerShell na Pasta do Projeto

```powershell
cd "C:\Users\Luis Ricardo\OneDrive\Documentos(1)\Prodjeto"
```

### 3️⃣ Criar Ambiente Virtual

```powershell
# Criar
python -m venv venv

# Ativar
venv\Scripts\activate
```

Resultado esperado: `(venv) C:\Users\...\Prodjeto>`

### 4️⃣ Instalar Dependências

```powershell
pip install -r requirements.txt
```

⏳ Aguarde 5-10 minutos (primeira vez)

### 5️⃣ Executar a Aplicação

```powershell
python main.py
```

🎉 **Pronto!** A interface gráfica abrirá.

---

## 📋 Checklist Rápido

- [ ] Python 3.8+ instalado
- [ ] FFmpeg no PATH
- [ ] venv criado e ativado
- [ ] requirements.txt instalado
- [ ] python main.py executado
- [ ] Interface apareceu ✅

---

## ❌ Algo Deu Errado?

### "python não encontrado"
```powershell
# Reinstale Python
# Baixe de: https://www.python.org/downloads/
# Marque: "Add Python to PATH"
# Reinicie PowerShell
```

### "ffmpeg não encontrado"
```powershell
# Opção 1: Chocolatey (recomendado)
choco install ffmpeg

# Opção 2: Adicionar ao PATH manualmente
# Veja: GUIA_INSTALACAO_COMPLETO.md
```

### "Erro ao instalar dependências"
```powershell
# Atualizar pip
python -m pip install --upgrade pip

# Tentar novamente
pip install -r requirements.txt

# Se falhar ainda, instalar individualmente
pip install PyQt6
pip install sounddevice
pip install openai-whisper
```

### "Erro ao ativar venv"
```powershell
# Tente:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
. venv\Scripts\Activate.ps1
```

---

## 📚 Documentação Completa

Para detalhes sobre:
- Gravação de reuniões
- Transcrição
- Configuração de áudio
- Troubleshooting avançado

👉 Leia: **`GUIA_INSTALACAO_COMPLETO.md`**

---

## ✨ Próximos Passos

1. ✅ Configurar microfone (aba "Dispositivos")
2. ✅ Fazer gravação de teste (5 minutos)
3. ✅ Testar transcrição
4. ✅ Pronto para reunião real!

---

**Versão:** 2.0  
**Atualizado:** 4 de Dezembro de 2025

## ✅ Pronto!

A janela deve abrir com:
- **Aba 1:** Gravação (Iniciar/Parar)
- **Aba 2:** Configurações (Dispositivo, API, etc)

---

## 🎬 Primeiro Uso

1. Abrir aba **"Configurações"**
2. Selecionar microfone
3. Cole sua chave OpenAI
4. Clique **"Salvar Configurações"**
5. Voltar para aba **"Gravação"**
6. Clique **"▶ Iniciar Gravação"**
7. Fale algo por 30 segundos
8. Clique **"⏹ Parar Gravação"**
9. Aguarde transcrição (1-2 min)
10. Clique **"💾 Exportar TXT"** para salvar

---

## 🆘 Se não funcionar

| Problema | Solução |
|----------|---------|
| "venv não é reconhecido" | Verificar se Python está no PATH |
| "PyQt6 não encontrado" | `pip install PyQt6` |
| "Sem som gravado" | Verificar volume microfone (Windows > Som) |
| "API key inválida" | Copiar chave exata de https://platform.openai.com/api-keys |

---

## 📚 Documentação Completa

Para guias mais detalhados:
- **README.md** - Documentação completa
- **PASSO_A_PASSO.md** - Guia visual passo-a-passo
- **REQUISITOS_INSTALACAO.md** - Requisitos de sistema
- **SUMARIO_ARQUITETURA.md** - Arquitetura técnica

---

**Pronto para gravar suas reuniões! 🎙️**
