# 🚀 INÍCIO RÁPIDO - MEETING RECORDER

**⏱️ Tempo Total: 10-15 minutos**

---

## 📖 VERSÃO RESUMIDA

### 1️⃣ Instalar Python
- Download: https://www.python.org/downloads/
- ✅ Marcar "Add Python to PATH"

### 2️⃣ Abrir PowerShell (Windows)
```powershell
cd "C:\Users\[SeuUsuario]\OneDrive\Documentos(1)\Prodjeto"
```

### 3️⃣ Criar Ambiente Virtual
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 4️⃣ Instalar Dependências
```powershell
pip install -r requirements.txt
```

### 5️⃣ Configurar Chave OpenAI
```powershell
# Abrir arquivo .env (Bloco de Notas)
notepad .env

# Substituir "your_api_key_here" pela sua chave:
# OPENAI_API_KEY=sk-seu-token-aqui
```

**Como obter chave:**
- https://platform.openai.com/api-keys
- Fazer login / Criar conta
- Criar nova secret key
- Copiar a chave (começa com "sk-")

### 6️⃣ Executar
```powershell
python main.py
```

---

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
