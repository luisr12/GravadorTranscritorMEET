"""
Arquivo __init__.py para o módulo src
Inicializa os componentes principais
"""

from src.audio_device_manager import AudioDeviceManager, AudioDevice
from src.audio_recorder import AudioRecorder
from src.audio_file_manager import AudioFileManager
from src.stt_manager import SpeechToTextManager
from src.config_manager import ConfigManager
from src.meeting_recorder import MeetingRecorderApp

__all__ = [
    'AudioDeviceManager',
    'AudioDevice',
    'AudioRecorder',
    'AudioFileManager',
    'SpeechToTextManager',
    'ConfigManager',
    'MeetingRecorderApp',
]
