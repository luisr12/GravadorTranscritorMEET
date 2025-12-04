"""
Testes unitários básicos
Executar: python -m pytest tests/
"""

import pytest
import numpy as np
from pathlib import Path
import tempfile
from src.config_manager import ConfigManager
from src.audio_device_manager import AudioDeviceManager
from src.audio_file_manager import AudioFileManager


class TestConfigManager:
    """Testes para ConfigManager"""
    
    def test_get_default_config(self):
        """Testa obtenção de configuração padrão"""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = ConfigManager(f"{tmpdir}/config.json")
            assert config.get('audio.sample_rate') == 16000
            assert config.get('audio.channels') == 1
    
    def test_set_config(self):
        """Testa definição de configuração"""
        with tempfile.TemporaryDirectory() as tmpdir:
            config = ConfigManager(f"{tmpdir}/config.json")
            config.set('audio.sample_rate', 44100)
            assert config.get('audio.sample_rate') == 44100
    
    def test_save_and_load_config(self):
        """Testa salvar e carregar configuração"""
        with tempfile.TemporaryDirectory() as tmpdir:
            config_file = f"{tmpdir}/config.json"
            
            # Criar e salvar
            config1 = ConfigManager(config_file)
            config1.set('audio.sample_rate', 44100)
            config1.save_config()
            
            # Carregar
            config2 = ConfigManager(config_file)
            assert config2.get('audio.sample_rate') == 44100


class TestAudioDeviceManager:
    """Testes para AudioDeviceManager"""
    
    def test_get_devices(self):
        """Testa obtenção de dispositivos"""
        manager = AudioDeviceManager()
        input_devices = manager.get_input_devices()
        assert isinstance(input_devices, list)
        assert len(input_devices) > 0
    
    def test_get_default_device(self):
        """Testa obtenção de dispositivo padrão"""
        manager = AudioDeviceManager()
        device = manager.get_default_input_device()
        assert device is not None


class TestAudioFileManager:
    """Testes para AudioFileManager"""
    
    def test_create_meeting_folder(self):
        """Testa criação de pasta de reunião"""
        with tempfile.TemporaryDirectory() as tmpdir:
            manager = AudioFileManager(tmpdir)
            meeting_dir = manager.create_meeting_folder("Test Meeting")
            
            assert meeting_dir.exists()
            assert "Test_Meeting" in str(meeting_dir)
    
    def test_save_audio_wav(self):
        """Testa salvamento de áudio WAV"""
        with tempfile.TemporaryDirectory() as tmpdir:
            manager = AudioFileManager(tmpdir)
            meeting_dir = manager.create_meeting_folder("Test")
            
            # Criar áudio de teste
            sample_rate = 16000
            audio_data = np.random.randn(sample_rate)  # 1 segundo
            
            file_path = meeting_dir / "test_audio.wav"
            success = manager.save_audio_wav(audio_data, sample_rate, file_path)
            
            assert success
            assert file_path.exists()
    
    def test_save_transcript(self):
        """Testa salvamento de transcrição"""
        with tempfile.TemporaryDirectory() as tmpdir:
            manager = AudioFileManager(tmpdir)
            meeting_dir = manager.create_meeting_folder("Test")
            
            transcript_text = "This is a test transcript."
            success = manager.save_transcript(meeting_dir, transcript_text, format="txt")
            
            assert success
            assert (meeting_dir / "transcript.txt").exists()
    
    def test_save_metadata(self):
        """Testa salvamento de metadados"""
        with tempfile.TemporaryDirectory() as tmpdir:
            manager = AudioFileManager(tmpdir)
            meeting_dir = manager.create_meeting_folder("Test")
            
            metadata = {
                'title': 'Test Meeting',
                'language': 'en',
                'duration': 120
            }
            success = manager.save_metadata(meeting_dir, metadata)
            
            assert success
            assert (meeting_dir / "metadata.json").exists()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
