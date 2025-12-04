# 🎙️ Captura de Áudio do Sistema (Stereo Mix)

## Problema
Quando você faz uma reunião online (Teams, Zoom, Google Meet), o áudio que sai pelos **alto-falantes** não é capturado automaticamente - apenas o áudio do seu **microfone** é gravado.

## Solução: Ativar Stereo Mix

O "Stereo Mix" permite que o Windows grave tudo que é reproduzido nos alto-falantes. É como um "loopback" do áudio do sistema.

## ✅ Passo a Passo para Ativar (Windows 10/11)

### 1. Abrir Configurações de Som
- Clique com **botão direito** no ícone de som no canto inferior direito da tela
- Selecione **"Abrir Configurações de Som"** ou **"Sound Settings"**

### 2. Localizar Gravação Avançada
Na aba **"Som"**, procure por:
- **"Configurações de Entrada Avançadas"** (Advanced) 
- Ou clique em **"Volume e dispositivos"** → **"Gravação Avançada"**

### 3. Ativar Stereo Mix
1. Vá para a aba **"Gravação"**
2. Se não ver "Stereo Mix", clique com botão direito em um espaço vazio e marque:
   - ✓ "Mostrar dispositivos desativados"
   - ✓ "Mostrar dispositivos desconectados"
3. Procure por **"Stereo Mix"** ou **"Wave Out Mix"**
4. Clique com **botão direito** e selecione **"Ativar"**
5. Clique em **"Definir como dispositivo padrão"** (opcional)
6. Clique **"Aplicar"** e **"OK"**

### 4. Verificar se Funcionou
- Reinicie a aplicação Meeting Recorder
- A interface deve mostrar: **"✅ Captura de áudio do sistema ativada"**

## 📝 Se Não Encontrar Stereo Mix

Se o seu driver de áudio não suporta Stereo Mix, você tem alternativas:

### Opção 1: VB-Audio Virtual Cable (Recomendado)
1. Baixe em: https://vb-audio.com/Cable/
2. Instale e reinicie
3. Use como dispositivo de captura

### Opção 2: Usar apenas Microfone
- A aplicação vai funcionar normalmente capturando apenas seu microfone
- Os comentários dos outros participantes podem ser menos claros na transcrição

## 🔧 Solução de Problemas

**P: Ativei Stereo Mix mas não aparece na aplicação**
- Reinicie a aplicação
- Verifique se Stereo Mix está realmente ativado (com ✓ verde)

**P: Aparece "Gravando apenas microfone"**
- Seu driver de áudio não suporta Stereo Mix
- Tente instalar a versão mais recente do driver de áudio

**P: O áudio fica muito alto/baixo**
- Na aba "Gravação", clique com botão direito em Stereo Mix
- Ajuste o **"Nível"** (volume) para 50-70%

**P: Som distorcido durante a gravação**
- Reduza o volume do Stereo Mix
- Ou reduza o volume geral do seu PC durante a reunião

## 🎯 Resultado Esperado

Quando gravando com Stereo Mix ativado:
- ✅ Seu áudio (microfone) será capturado
- ✅ Áudio da reunião (todos os participantes) será capturado
- ✅ A transcrição será muito mais completa e precisa
- ✅ Você terá um registro completo da conversa

## 📊 Comparação

| Sem Stereo Mix | Com Stereo Mix |
|---|---|
| Apenas sua voz | Sua voz + todos os participantes |
| Transcrição incompleta | Transcrição completa |
| 1 áudio | 2 áudios (microfone + sistema) |

---

**Dica:** Teste a captura fazendo uma gravação de teste com Stereo Mix antes de uma reunião importante!
