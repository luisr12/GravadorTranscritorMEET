"""
Audio File Manager Module
Responsável pelo salvamento e gerenciamento de arquivos de áudio
"""

import numpy as np
import json
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict
import soundfile as sf
import logging

logger = logging.getLogger(__name__)


class AudioFileManager:
    """Gerencia salvamento de arquivos de áudio e metadados"""
    
    def __init__(self, base_dir: str = "./recordings"):
        """
        Inicializa o gerenciador de arquivos
        
        Args:
            base_dir: Diretório base para armazenar gravações
        """
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)
        
    def create_meeting_folder(self, meeting_title: str = "Meeting") -> Path:
        """
        Cria pasta para reunião com data e hora
        
        Args:
            meeting_title: Título da reunião
            
        Returns:
            Caminho da pasta criada
        """
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        folder_name = f"{timestamp}_{meeting_title.replace(' ', '_')}"
        meeting_dir = self.base_dir / folder_name
        
        meeting_dir.mkdir(parents=True, exist_ok=True)
        logger.info(f"Pasta de reunião criada: {meeting_dir}")
        
        return meeting_dir
    
    def save_audio_wav(self, 
                      audio_data: np.ndarray,
                      sample_rate: int,
                      file_path: Path) -> bool:
        """
        Salva dados de áudio em formato WAV
        
        Args:
            audio_data: Array numpy com áudio
            sample_rate: Taxa de amostragem
            file_path: Caminho do arquivo a salvar
            
        Returns:
            True se salvou com sucesso
        """
        try:
            # Garantir que o diretório existe
            file_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Normalizar áudio se necessário
            if np.max(np.abs(audio_data)) > 1.0:
                audio_data = audio_data / np.max(np.abs(audio_data))
            
            sf.write(str(file_path), audio_data, sample_rate)
            logger.info(f"Áudio salvo: {file_path}")
            return True
        
        except Exception as e:
            logger.error(f"Erro ao salvar áudio: {e}")
            return False
    
    def save_metadata(self,
                     meeting_dir: Path,
                     metadata: Dict) -> bool:
        """
        Salva metadados da reunião em JSON
        
        Args:
            meeting_dir: Diretório da reunião
            metadata: Dicionário com metadados
            
        Returns:
            True se salvou com sucesso
        """
        try:
            metadata_file = meeting_dir / "metadata.json"
            
            # Adicionar timestamp se não houver
            if 'timestamp' not in metadata:
                metadata['timestamp'] = datetime.now().isoformat()
            
            with open(metadata_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Metadados salvos: {metadata_file}")
            return True
        
        except Exception as e:
            logger.error(f"Erro ao salvar metadados: {e}")
            return False
    
    def save_transcript(self,
                       meeting_dir: Path,
                       transcript: str,
                       format: str = "txt") -> bool:
        """
        Salva transcrição em arquivo
        
        Args:
            meeting_dir: Diretório da reunião
            transcript: Texto da transcrição
            format: Formato (txt ou json)
            
        Returns:
            True se salvou com sucesso
        """
        try:
            if format == "txt":
                file_path = meeting_dir / "transcript.txt"
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(transcript)
            
            elif format == "json":
                file_path = meeting_dir / "transcript.json"
                transcript_data = {
                    'text': transcript,
                    'timestamp': datetime.now().isoformat(),
                    'language': 'en'
                }
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(transcript_data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Transcrição salva: {file_path}")
            return True
        
        except Exception as e:
            logger.error(f"Erro ao salvar transcrição: {e}")
            return False
    
    def get_meeting_recordings(self) -> list:
        """Retorna lista de reuniões gravadas"""
        if not self.base_dir.exists():
            return []
        
        meetings = [d.name for d in self.base_dir.iterdir() if d.is_dir()]
        return sorted(meetings, reverse=True)
