# 📦 Guia Completo: Criar Instalador do Meeting Recorder

Este guia explica como criar um executável (.exe) profissional e um instalador para distribuir o Meeting Recorder em qualquer computador Windows.

## 🎯 Objetivo Final

Você terá dois arquivos principais:
1. **MeetingRecorder.exe** - Executável standalone (funciona em qualquer PC)
2. **MeetingRecorderSetup.exe** - Instalador profissional com atalhos de menu

## 📋 Pré-requisitos

### 1️⃣ Python 3.8+ instalado
```powershell
python --version  # Verificar versão
```

### 2️⃣ FFmpeg instalado e no PATH
```powershell
# Verificar se FFmpeg está instalado
ffmpeg -version

# Se não estiver, instalar com chocolatey:
choco install ffmpeg

# Ou baixar manualmente: https://ffmpeg.org/download.html
```

### 3️⃣ Dependências do projeto instaladas
```powershell
cd "C:\Users\Luis Ricardo\OneDrive\Documentos(1)\Prodjeto"
pip install -r requirements.txt
```

### 4️⃣ (Opcional) NSIS para criar instalador profissional
```powershell
# Instalar com Chocolatey:
choco install nsis

# Ou baixar de: https://nsis.sourceforge.io/Download
```

## 🚀 Passo-a-Passo: Criar Instalador

### Opção A: Método Automático (Recomendado) ⭐

```powershell
# 1. Abrir PowerShell na pasta do projeto
cd "C:\Users\Luis Ricardo\OneDrive\Documentos(1)\Prodjeto"

# 2. Executar script de build
python build_installer.py
```

**O que acontecerá:**
- ✅ Instalará PyInstaller automaticamente
- ✅ Compilará o executável
- ✅ Criará o instalador NSIS
- ✅ Gerará arquivo `MeetingRecorderSetup.exe`

**Arquivos criados:**
```
dist/
├── MeetingRecorder.exe          ← Executável standalone
└── [bibliotecas necessárias]

MeetingRecorderSetup.exe         ← Instalador (se NSIS instalado)
```

---

### Opção B: Método Manual (Passo-a-Passo)

#### Passo 1: Instalar PyInstaller
```powershell
pip install pyinstaller
```

#### Passo 2: Compilar Executável
```powershell
cd "C:\Users\Luis Ricardo\OneDrive\Documentos(1)\Prodjeto"

pyinstaller main.py `
    --onefile `
    --windowed `
    --name=MeetingRecorder `
    --add-data "config:config" `
    --add-data "ui:ui" `
    --add-data "src:src" `
    --add-data "utils:utils" `
    --hidden-import=PyQt6 `
    --hidden-import=sounddevice `
    --hidden-import=numpy `
    --hidden-import=scipy `
    --hidden-import=openai_whisper `
    --hidden-import=ffmpeg `
    --hidden-import=librosa `
    --hidden-import=silero_vad
```

**Resultado:** Executável em `dist/MeetingRecorder.exe`

#### Passo 3: Testar o Executável
```powershell
# Executar para verificar se funciona
"C:\Users\Luis Ricardo\OneDrive\Documentos(1)\Prodjeto\dist\MeetingRecorder.exe"
```

#### Passo 4: Criar Instalador NSIS (Opcional)

**A.** Baixar NSIS: https://nsis.sourceforge.io/Download

**B.** Instalar NSIS

**C.** O arquivo `installer.nsi` já foi criado automaticamente

**D.** Compilar com NSIS:
```powershell
# Encontre o caminho do makensis.exe (geralmente em Arquivos de Programa)
& "C:\Program Files (x86)\NSIS\makensis.exe" installer.nsi
```

---

## ✅ Distribuindo o Instalador

### Para Usar em Outro Computador:

1. **Copiar apenas um arquivo:**
   ```
   MeetingRecorderSetup.exe  (se tiver NSIS)
   ```
   ou
   ```
   dist/MeetingRecorder.exe  (executável direto)
   ```

2. **No outro PC:**
   - Executar o `.exe`
   - Clica em "Instalar"
   - Pronto! ✅

### Requisitos no Outro PC:
- ✅ Windows 7+
- ✅ FFmpeg instalado (ou incluir no instalador)
- ✅ Nenhuma instalação de Python necessária

---

## 🔧 Troubleshooting

### "Erro: FFmpeg não encontrado"
```powershell
# Instalar FFmpeg
choco install ffmpeg

# Ou adicionar ao PATH manualmente
# Guia: https://www.architectryan.com/add-to-the-path-on-windows/
```

### "Erro: NSIS não encontrado"
- Instalar NSIS de: https://nsis.sourceforge.io/Download
- Ou usar apenas o executável `MeetingRecorder.exe` sem instalador

### "O executável é grande demais"
- Instalado dependências que não são usadas?
- Verificar se todas as bibliotecas em `requirements.txt` são necessárias
- Usar `pyinstaller --optimize=2` para mais compressão

### "Erro ao executar o .exe em outro PC"
- Verificar se FFmpeg está instalado no outro PC
- Tentar incluir FFmpeg no instalador (configuração avançada)
- Executar em modo debug: `MeetingRecorder.exe --debug`

---

## 📊 Comparação: Métodos de Distribuição

| Método | Arquivo | Tamanho | Facilidade | Instalação |
|--------|---------|---------|-----------|-----------|
| **Executável Direto** | `.exe` | ~150-300MB | ⭐⭐⭐⭐⭐ | Executar apenas |
| **Instalador NSIS** | `.exe` | ~80-150MB | ⭐⭐⭐⭐ | Wizard + Atalhos |
| **Python Puro** | `.zip` | ~50MB | ⭐⭐ | pip install -r requirements.txt |

---

## 🎓 O que o PyInstaller Faz?

1. **Analisa** seu código Python
2. **Encontra** todas as dependências
3. **Empacota** tudo em um único `.exe`
4. **Extrai** automaticamente quando executado
5. **Roda** sem Python instalado no PC

---

## 💡 Dicas Pro

### Adicionar Ícone Personalizado
```powershell
# Criar/adicionar arquivo .ico
# Depois usar na compilação:
# --icon="caminho/para/seu/icon.ico"
```

### Incluir Arquivos Extras
```powershell
# --add-data "pasta_origem:pasta_destino"
```

### Otimizar Tamanho
```powershell
# Usar UPX (compressor)
pip install upx
pyinstaller --upx-dir=C:\upx main.py
```

---

## 📞 Próximos Passos

1. ✅ Executar `python build_installer.py`
2. ✅ Testar o `MeetingRecorder.exe`
3. ✅ Criar `MeetingRecorderSetup.exe` com NSIS
4. ✅ Distribuir para outros usuários
5. ✅ Sucesso! 🎉

---

## 📚 Referências

- **PyInstaller Docs:** https://pyinstaller.org/
- **NSIS Docs:** https://nsis.sourceforge.io/Docs/
- **FFmpeg Download:** https://ffmpeg.org/download.html
- **Python Packaging:** https://packaging.python.org/

---

**Dúvidas?** Verifique o arquivo `build_installer.py` para ajustes avançados.
