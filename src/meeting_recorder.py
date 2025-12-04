"""
Main Application Manager Module
Orquestra todos os componentes da aplicação
"""

from src.audio_device_manager import AudioDeviceManager
from src.audio_recorder import AudioRecorder
from src.audio_file_manager import AudioFileManager
from src.stt_manager import SpeechToTextManager
from src.config_manager import ConfigManager
import numpy as np
from pathlib import Path
from typing import Optional, Callable
import logging

logger = logging.getLogger(__name__)


class MeetingRecorderApp:
    """Aplicação principal de gravação de reuniões"""
    
    def __init__(self, config_file: str = "config/settings.json"):
        """
        Inicializa a aplicação
        
        Args:
            config_file: Caminho do arquivo de configuração
        """
        # Gerenciadores
        self.config = ConfigManager(config_file)
        self.device_manager = AudioDeviceManager()
        self.recorder = None
        self.file_manager = AudioFileManager(self.config.get('storage.base_dir'))
        self.stt_manager = None
        
        # Estado
        self.is_recording = False
        self.current_meeting_dir = None
        self.transcript = ""
        self.callbacks = {
            'on_recording_started': None,
            'on_recording_stopped': None,
            'on_transcript_update': None,
        }
        
        logger.info("Aplicação inicializada")
    
    def initialize_stt(self, model_name: Optional[str] = None) -> bool:
        """
        Inicializa o gerenciador de transcrição local
        
        Args:
            model_name: Nome do modelo ('base', 'small', 'medium', 'large')
                       Usa configuração se não fornecido
            
        Returns:
            True se inicializado com sucesso
        """
        try:
            model = model_name or self.config.get('stt.model_name', 'base')
            language = self.config.get('stt.language', 'en')
            
            logger.info(f"Inicializando transcrição local com modelo: {model}")
            
            self.stt_manager = SpeechToTextManager(
                model_name=model,
                language=language
            )
            
            logger.info("STT Manager (Whisper local) inicializado")
            return True
        
        except Exception as e:
            logger.error(f"Erro ao inicializar STT: {e}")
            return False
    
    def start_recording(self, meeting_title: str = "") -> bool:
        """
        Inicia gravação de reunião
        
        Args:
            meeting_title: Título da reunião
            
        Returns:
            True se iniciou com sucesso
        """
        try:
            if self.is_recording:
                logger.warning("Gravação já está em progresso")
                return False
            
            # Criar pasta para reunião
            title = meeting_title or self.config.get('meeting.title')
            self.current_meeting_dir = self.file_manager.create_meeting_folder(title)
            
            # Inicializar gravador com suporte a loopback
            device_id = self.config.get('audio.device_id')
            
            # Tentar obter dispositivo de loopback para capturar áudio do sistema
            loopback_device_id = None
            loopback_device = self.device_manager.get_loopback_device()
            if loopback_device:
                loopback_device_id = loopback_device.device_id
                logger.info(f"Gravação será feita com microfone + áudio do sistema")
            
            self.recorder = AudioRecorder(
                sample_rate=self.config.get('audio.sample_rate'),
                channels=self.config.get('audio.channels'),
                chunk_size=self.config.get('audio.chunk_size'),
                device_id=device_id,
                loopback_device_id=loopback_device_id
            )
            
            self.recorder.start_recording()
            self.is_recording = True
            self.transcript = ""
            
            logger.info(f"Gravação iniciada: {title}")
            
            if self.callbacks['on_recording_started']:
                self.callbacks['on_recording_started']()
            
            return True
        
        except Exception as e:
            logger.error(f"Erro ao iniciar gravação: {e}")
            self.is_recording = False
            return False
    
    def stop_recording(self) -> bool:
        """
        Para a gravação e processa o áudio
        
        Returns:
            True se parou com sucesso
        """
        try:
            if not self.is_recording or not self.recorder:
                logger.warning("Nenhuma gravação ativa")
                return False
            
            # Obter dados de áudio
            audio_data = self.recorder.stop_recording()
            self.is_recording = False
            
            if audio_data.size == 0:
                logger.warning("Nenhum áudio foi gravado")
                return False
            
            # Salvar arquivo de áudio
            if self.config.get('meeting.save_raw_audio'):
                audio_file = self.current_meeting_dir / "raw_audio.wav"
                self.file_manager.save_audio_wav(
                    audio_data,
                    self.config.get('audio.sample_rate'),
                    audio_file
                )
            
            logger.info("Gravação parada com sucesso")
            
            if self.callbacks['on_recording_stopped']:
                self.callbacks['on_recording_stopped']()
            
            return True
        
        except Exception as e:
            logger.error(f"Erro ao parar gravação: {e}")
            return False
    
    def transcribe_last_recording(self) -> bool:
        """
        Transcreve a última gravação
        
        Returns:
            True se transcreveu com sucesso
        """
        try:
            if not self.recorder or not self.current_meeting_dir:
                logger.error("Nenhuma gravação para transcrever")
                return False
            
            if not self.stt_manager:
                logger.error("STT Manager não inicializado")
                return False
            
            audio_file = self.current_meeting_dir / "raw_audio.wav"
            
            if not audio_file.exists():
                logger.error(f"Arquivo de áudio não encontrado: {audio_file}")
                return False
            
            # Transcrever
            result = self.stt_manager.transcribe_file(str(audio_file))
            
            if result and result.get('status') == 'success':
                self.transcript = result.get('text', '')
                
                # Salvar transcrição
                if self.config.get('meeting.save_transcript'):
                    format = self.config.get('storage.transcript_format')
                    self.file_manager.save_transcript(
                        self.current_meeting_dir,
                        self.transcript,
                        format=format
                    )
                
                # Salvar metadados
                metadata = {
                    'title': self.config.get('meeting.title'),
                    'stt_provider': self.config.get('stt.provider'),
                    'language': self.config.get('stt.language'),
                    'audio_file': 'raw_audio.wav',
                    'transcript_format': self.config.get('storage.transcript_format'),
                }
                self.file_manager.save_metadata(self.current_meeting_dir, metadata)
                
                logger.info("Transcrição concluída com sucesso")
                
                if self.callbacks['on_transcript_update']:
                    self.callbacks['on_transcript_update'](self.transcript)
                
                return True
            else:
                error = result.get('error', 'Erro desconhecido')
                logger.error(f"Erro na transcrição: {error}")
                return False
        
        except Exception as e:
            logger.error(f"Erro ao transcrever: {e}")
            return False
    
    def set_callback(self, event: str, callback: Callable) -> None:
        """
        Define callback para evento
        
        Args:
            event: Nome do evento
            callback: Função callback
        """
        if event in self.callbacks:
            self.callbacks[event] = callback
    
    def get_transcript(self) -> str:
        """Retorna a transcrição atual"""
        return self.transcript
    
    def get_current_meeting_dir(self) -> Optional[Path]:
        """Retorna diretório da reunião atual"""
        return self.current_meeting_dir
