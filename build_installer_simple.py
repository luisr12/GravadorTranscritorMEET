"""
Script simplificado para construir o instalador do Meeting Recorder
Versao rapida - sem packages opcionais
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

# Configurar encoding
if sys.stdout.encoding and 'utf' not in sys.stdout.encoding.lower():
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def main():
    project_root = Path(__file__).parent
    dist_dir = project_root / "dist"
    
    print("[INFO] ========================================")
    print("[INFO] Compilador de Executavel")
    print("[INFO] ========================================")
    
    # Limpar diretório anterior
    print("[INFO] Limpando diretorios anteriores...")
    if dist_dir.exists():
        shutil.rmtree(dist_dir)
    if (project_root / "build").exists():
        shutil.rmtree(project_root / "build")
    
    # Instalar PyInstaller
    print("\n[INFO] Verificando PyInstaller...")
    result = subprocess.run(
        f'"{sys.executable}" -m pip install --quiet pyinstaller',
        shell=True,
        cwd=str(project_root)
    )
    if result.returncode != 0:
        print("[ERRO] Falha ao instalar PyInstaller")
        sys.exit(1)
    
    # Compilar
    print("\n[INFO] Compilando executavel...")
    print("[INFO] Isto pode levar alguns minutos...")
    print("[INFO] ========================================")
    
    exe_path = str(project_root / "main.py")
    dist_path = str(dist_dir)
    
    # Comando simplificado
    cmd = (
        f'"{sys.executable}" -m PyInstaller '
        f'"{exe_path}" '
        '--onefile '
        '--windowed '
        '--name=MeetingRecorder '
        f'--distpath="{dist_path}" '
        '--hidden-import=PyQt6 '
        '--hidden-import=sounddevice '
        '--hidden-import=numpy '
        '--hidden-import=scipy '
        '--hidden-import=openai_whisper '
        '--hidden-import=ffmpeg '
        '--hidden-import=librosa '
        '--hidden-import=silero_vad '
        '-y'
    )
    
    result = subprocess.run(cmd, shell=True, cwd=str(project_root))
    
    if result.returncode != 0:
        print("\n[ERRO] Falha ao compilar com PyInstaller")
        print("[DICA] Tente executar novamente ou verifique os logs")
        sys.exit(1)
    
    # Sucesso
    exe_file = dist_dir / "MeetingRecorder.exe"
    
    print("\n[INFO] ========================================")
    if exe_file.exists():
        file_size = exe_file.stat().st_size / (1024 * 1024)  # MB
        print(f"[OK] Executavel criado com sucesso!")
        print(f"[INFO] Arquivo: {exe_file}")
        print(f"[INFO] Tamanho: {file_size:.2f} MB")
        print("[INFO] ========================================")
        print(f"\nO executavel esta pronto para usar!")
        print(f"Voce pode executar diretamente ou distribuir para outros PCs.")
    else:
        print("[ERRO] Executavel nao foi criado")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[INFO] Compilacao cancelada pelo usuario")
        sys.exit(0)
    except Exception as e:
        print(f"[ERRO] {e}")
        sys.exit(1)
