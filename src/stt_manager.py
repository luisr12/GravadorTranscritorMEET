"""
Speech-to-Text Manager Module
Gerencia transcrição de áudio usando Whisper local (offline)
"""

import whisper
import numpy as np
from pathlib import Path
from typing import Optional, Dict
import logging
import json
import os
import sys

# Adicionar FFmpeg ao PATH para Windows
ffmpeg_path = r"C:\ffmpeg-master-latest-win64-gpl\bin"
if sys.platform == "win32" and os.path.exists(ffmpeg_path):
    if ffmpeg_path not in os.environ.get("PATH", ""):
        os.environ["PATH"] = f"{ffmpeg_path};{os.environ.get('PATH', '')}"

logger = logging.getLogger(__name__)


class SpeechToTextManager:
    """Gerencia transcrição de áudio com Whisper local (offline)"""
    
    def __init__(self, model_name: str = "base", language: str = "en"):
        """
        Inicializa o gerenciador STT com Whisper local
        
        Args:
            model_name: Nome do modelo ('tiny', 'base', 'small', 'medium', 'large')
            language: Código do idioma (en, pt, es, etc)
        """
        logger.info(f"Carregando modelo Whisper local: {model_name}")
        self.model = whisper.load_model(model_name)
        self.model_name = model_name
        self.language = language
    
    def transcribe_file(self, audio_file_path: str) -> Optional[Dict]:
        """
        Transcreve arquivo de áudio usando Whisper local
        
        Args:
            audio_file_path: Caminho do arquivo de áudio
            
        Returns:
            Dicionário com transcrição e metadados
        """
        try:
            # Converter para string Path absoluto
            import os
            abs_path = os.path.abspath(audio_file_path)
            
            # Verificar se arquivo existe
            if not os.path.exists(abs_path):
                raise FileNotFoundError(f"Arquivo não encontrado: {abs_path}")
            
            logger.info(f"Iniciando transcrição: {abs_path}")
            
            # Transcrever com Whisper (passar como string)
            result = self.model.transcribe(
                str(abs_path),
                language=self.language,
                verbose=False
            )
            
            logger.info(f"Transcrição concluída: {abs_path}")
            
            return {
                'text': result['text'],
                'model': self.model_name,
                'language': self.language,
                'status': 'success',
                'language_confidence': result.get('language', 'unknown')
            }
        
        except Exception as e:
            logger.error(f"Erro ao transcrever: {e}")
            import traceback
            logger.error(f"Traceback: {traceback.format_exc()}")
            return {
                'text': '',
                'error': str(e),
                'status': 'error'
            }
    
    def transcribe_audio_array(self, 
                               audio_data: np.ndarray,
                               sample_rate: int,
                               format: str = "wav") -> Optional[Dict]:
        """
        Transcreve array numpy de áudio usando Whisper local
        
        Args:
            audio_data: Array numpy com áudio
            sample_rate: Taxa de amostragem
            format: Formato do áudio (wav, mp3, etc)
            
        Returns:
            Dicionário com transcrição
        """
        import tempfile
        import soundfile as sf
        
        try:
            # Criar arquivo temporário
            with tempfile.NamedTemporaryFile(suffix=f'.{format}', delete=False) as tmp_file:
                tmp_path = tmp_file.name
                sf.write(tmp_path, audio_data, sample_rate, format=format)
            
            logger.info("Transcrevendo array de áudio")
            
            # Transcrever
            result = self.model.transcribe(
                tmp_path,
                language=self.language,
                verbose=False
            )
            
            # Limpar arquivo temporário
            Path(tmp_path).unlink()
            
            logger.info("Transcrição de array concluída")
            
            return {
                'text': result['text'],
                'model': self.model_name,
                'language': self.language,
                'status': 'success',
                'language_confidence': result.get('language', 'unknown')
            }
        
        except Exception as e:
            logger.error(f"Erro ao transcrever array: {e}")
            return {
                'text': '',
                'error': str(e),
                'status': 'error'
            }
    
    def set_language(self, language_code: str) -> None:
        """
        Define idioma para transcrição
        
        Args:
            language_code: Código do idioma (pt, en, es, fr, etc)
        """
        self.language = language_code
        logger.info(f"Idioma definido para: {language_code}")
    
    def get_model_info(self) -> Dict:
        """Retorna informações sobre o modelo carregado"""
        return {
            'model_name': self.model_name,
            'language': self.language,
            'type': 'local-whisper',
            'offline': True
        }
