"""
Audio Device Manager Module
Gerencia detecção e seleção de dispositivos de áudio
"""

import sounddevice as sd
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)


class AudioDevice:
    """Representa um dispositivo de áudio"""
    
    def __init__(self, device_id: int, name: str, channels: int, 
                 sample_rate: float, is_input: bool, is_output: bool):
        self.device_id = device_id
        self.name = name
        self.channels = channels
        self.sample_rate = sample_rate
        self.is_input = is_input
        self.is_output = is_output
    
    def __repr__(self):
        return f"AudioDevice({self.device_id}, {self.name}, {self.channels}ch, {self.sample_rate}Hz)"


class AudioDeviceManager:
    """Gerencia dispositivos de áudio do sistema"""
    
    def __init__(self):
        self.input_devices: List[AudioDevice] = []
        self.output_devices: List[AudioDevice] = []
        self.refresh_devices()
    
    def refresh_devices(self) -> None:
        """Atualiza lista de dispositivos de áudio disponíveis"""
        self.input_devices = []
        self.output_devices = []
        
        devices = sd.query_devices()
        
        for device_id, device_info in enumerate(devices):
            device = AudioDevice(
                device_id=device_id,
                name=device_info['name'],
                channels=device_info['max_input_channels'],
                sample_rate=device_info['default_samplerate'],
                is_input=device_info['max_input_channels'] > 0,
                is_output=device_info['max_output_channels'] > 0
            )
            
            if device.is_input:
                self.input_devices.append(device)
            if device.is_output:
                self.output_devices.append(device)
    
    def get_input_devices(self) -> List[AudioDevice]:
        """Retorna lista de dispositivos de entrada (microfones)"""
        return self.input_devices
    
    def get_output_devices(self) -> List[AudioDevice]:
        """Retorna lista de dispositivos de saída"""
        return self.output_devices
    
    def get_loopback_device(self) -> Optional[AudioDevice]:
        """
        Retorna dispositivo de loopback (captura de áudio do sistema)
        Em Windows, procura por WASAPI Loopback ou Stereo Mix
        
        Returns:
            AudioDevice do loopback se encontrado, None caso contrário
        """
        # Procurar por dispositivos de loopback (WASAPI Loopback, Stereo Mix, etc)
        # Suporta nomes em inglês e português
        loopback_keywords = [
            "loopback", 
            "stereo mix", 
            "estéreo mix",
            "mixagem estéreo",  # Nome em português
            "what you hear", 
            "wave out mix"
        ]
        
        for device in self.input_devices:
            device_name_lower = device.name.lower()
            if any(keyword in device_name_lower for keyword in loopback_keywords):
                logger.info(f"Dispositivo de loopback encontrado: {device.name}")
                return device
        
        logger.warning("Nenhum dispositivo de loopback (Stereo Mix/WASAPI Loopback) encontrado")
        return None
    
    def get_combined_device_for_recording(self, include_system_audio: bool = True) -> tuple:
        """
        Retorna configuração combinada para gravar áudio do microfone + sistema
        
        Args:
            include_system_audio: Se True, tenta incluir áudio do sistema
            
        Returns:
            Tupla (input_device_id, loopback_device_id ou None)
        """
        input_device = self.get_default_input_device()
        loopback_device = self.get_loopback_device() if include_system_audio else None
        
        return (
            input_device.device_id if input_device else None,
            loopback_device.device_id if loopback_device else None
        )
    
    def get_default_output_device(self) -> Optional[AudioDevice]:
        """Retorna dispositivo de saída padrão"""
        default_id = sd.default.device[1]
        for device in self.output_devices:
            if device.device_id == default_id:
                return device
        return None
    
    def get_default_output_device(self) -> Optional[AudioDevice]:
        """Retorna dispositivo de saída padrão"""
        default_id = sd.default.device[1]
        for device in self.output_devices:
            if device.device_id == default_id:
                return device
        return None
    
    def get_device_by_id(self, device_id: int) -> Optional[AudioDevice]:
        """Retorna dispositivo por ID"""
        all_devices = self.input_devices + self.output_devices
        for device in all_devices:
            if device.device_id == device_id:
                return device
        return None
    
    def get_device_by_name(self, name: str) -> Optional[AudioDevice]:
        """Retorna dispositivo por nome"""
        all_devices = self.input_devices + self.output_devices
        for device in all_devices:
            if name.lower() in device.name.lower():
                return device
        return None
    
    def list_devices_info(self) -> str:
        """Retorna string formatada com informações de todos os dispositivos"""
        info = "=== INPUT DEVICES ===\n"
        for device in self.input_devices:
            info += f"ID {device.device_id}: {device.name} ({device.channels} ch, {device.sample_rate}Hz)\n"
        
        info += "\n=== OUTPUT DEVICES ===\n"
        for device in self.output_devices:
            info += f"ID {device.device_id}: {device.name} ({device.channels} ch, {device.sample_rate}Hz)\n"
        
        return info
