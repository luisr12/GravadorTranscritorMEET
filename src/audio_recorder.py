"""
Audio Recorder Module
Responsável pela captura de áudio de entrada (microfone/loopback)
"""

import sounddevice as sd
import numpy as np
import threading
import queue
from datetime import datetime
from pathlib import Path
from typing import Optional, Callable, Tuple
import logging
import json

logger = logging.getLogger(__name__)


class AudioRecorder:
    """Classe para gravar áudio do sistema"""
    
    def __init__(self, 
                 sample_rate: int = 16000,
                 channels: int = 1,
                 chunk_size: int = 1024,
                 device_id: Optional[int] = None,
                 loopback_device_id: Optional[int] = None):
        """
        Inicializa o gravador de áudio
        
        Args:
            sample_rate: Taxa de amostragem em Hz
            channels: Número de canais (1=mono, 2=estéreo)
            chunk_size: Tamanho do buffer
            device_id: ID do dispositivo de entrada (microfone)
            loopback_device_id: ID do dispositivo de loopback (áudio do sistema)
        """
        self.sample_rate = sample_rate
        self.channels = channels
        self.chunk_size = chunk_size
        self.device_id = device_id
        self.loopback_device_id = loopback_device_id
        
        self.is_recording = False
        self.stream = None
        self.loopback_stream = None
        self.audio_queue = queue.Queue()
        self.loopback_queue = queue.Queue()
        self.thread = None
        self.audio_data = []
        self.loopback_data = []
        
        logger.info(f"AudioRecorder inicializado - Microfone: {device_id}, Loopback: {loopback_device_id}")
        
    def start_recording(self) -> None:
        """Inicia a gravação de áudio (microfone + sistema opcional)"""
        if self.is_recording:
            logger.warning("Gravação já está em progresso")
            return
        
        try:
            self.is_recording = True
            self.audio_data = []
            self.loopback_data = []
            
            # Iniciar gravação do microfone
            self.stream = sd.InputStream(
                device=self.device_id,
                samplerate=self.sample_rate,
                channels=self.channels,
                blocksize=self.chunk_size,
                callback=self._audio_callback,
                dtype=np.float32
            )
            self.stream.start()
            logger.info(f"Gravação de microfone iniciada (device: {self.device_id})")
            
            # Iniciar gravação do loopback (áudio do sistema) se disponível
            if self.loopback_device_id is not None:
                try:
                    self.loopback_stream = sd.InputStream(
                        device=self.loopback_device_id,
                        samplerate=self.sample_rate,
                        channels=self.channels,
                        blocksize=self.chunk_size,
                        callback=self._loopback_callback,
                        dtype=np.float32
                    )
                    self.loopback_stream.start()
                    logger.info(f"Gravação de áudio do sistema iniciada (device: {self.loopback_device_id})")
                except Exception as e:
                    logger.warning(f"Falha ao capturar áudio do sistema: {e}")
                    # Continuar com gravação só de microfone
        
        except Exception as e:
            logger.error(f"Erro ao iniciar gravação: {e}")
            self.is_recording = False
            raise
    
    def stop_recording(self) -> np.ndarray:
        """Para a gravação e retorna os dados de áudio (microfone + sistema mixados)"""
        if not self.is_recording:
            logger.warning("Nenhuma gravação ativa")
            return np.array([])
        
        try:
            self.is_recording = False
            
            # Parar stream de microfone
            if self.stream:
                self.stream.stop()
                self.stream.close()
                self.stream = None
            
            # Parar stream de loopback
            if self.loopback_stream:
                self.loopback_stream.stop()
                self.loopback_stream.close()
                self.loopback_stream = None
            
            # Coletar dados do microfone
            while not self.audio_queue.empty():
                try:
                    data = self.audio_queue.get(block=False)
                    self.audio_data.append(data)
                except queue.Empty:
                    break
            
            # Coletar dados do loopback
            while not self.loopback_queue.empty():
                try:
                    data = self.loopback_queue.get(block=False)
                    self.loopback_data.append(data)
                except queue.Empty:
                    break
            
            logger.info("Gravação parada")
            
            # Mixar áudio do microfone com áudio do sistema
            mic_audio = np.concatenate(self.audio_data) if self.audio_data else np.array([])
            loop_audio = np.concatenate(self.loopback_data) if self.loopback_data else np.array([])
            
            if len(mic_audio) > 0 and len(loop_audio) > 0:
                # Padronizar tamanho e mixar
                min_len = min(len(mic_audio), len(loop_audio))
                mixed = (mic_audio[:min_len] + loop_audio[:min_len]) / 2.0
                
                # Adicionar o que sobrou
                if len(mic_audio) > min_len:
                    mixed = np.concatenate([mixed, mic_audio[min_len:]])
                elif len(loop_audio) > min_len:
                    mixed = np.concatenate([mixed, loop_audio[min_len:]])
                
                logger.info(f"Áudio mixado - Microfone: {len(mic_audio)} samples, Sistema: {len(loop_audio)} samples")
                return mixed
            elif len(mic_audio) > 0:
                logger.info(f"Áudio apenas de microfone: {len(mic_audio)} samples")
                return mic_audio
            elif len(loop_audio) > 0:
                logger.info(f"Áudio apenas do sistema: {len(loop_audio)} samples")
                return loop_audio
            
            return np.array([])
        
        except Exception as e:
            logger.error(f"Erro ao parar gravação: {e}")
            raise
    
    def get_audio_data(self) -> np.ndarray:
        """Retorna os dados de áudio gravados"""
        return np.concatenate(self.audio_data) if self.audio_data else np.array([])
    
    def _audio_callback(self, indata, frames, time, status):
        """Callback para processar áudio do microfone em tempo real"""
        if status:
            logger.warning(f"Status de áudio (microfone): {status}")
        
        # Copiar dados para fila
        self.audio_queue.put(indata.copy())
        self.audio_data.append(indata.copy())
    
    def _loopback_callback(self, indata, frames, time, status):
        """Callback para processar áudio do sistema em tempo real"""
        if status:
            logger.warning(f"Status de áudio (loopback): {status}")
        
        # Copiar dados para fila
        self.loopback_queue.put(indata.copy())
        self.loopback_data.append(indata.copy())
    
    def clear_audio(self) -> None:
        """Limpa dados de áudio armazenados"""
        self.audio_data = []
        self.loopback_data = []
        while not self.audio_queue.empty():
            try:
                self.audio_queue.get(block=False)
            except queue.Empty:
                break
        while not self.loopback_queue.empty():
            try:
                self.loopback_queue.get(block=False)
            except queue.Empty:
                break
