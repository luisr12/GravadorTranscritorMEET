"""
Arquivo de entrada da aplicação
Execute este arquivo para iniciar o software
"""

import sys
import os
from pathlib import Path

# Adicionar diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent))

# Importar e executar a interface principal
from ui.main_window import main

if __name__ == '__main__':
    main()
