"""
Configuration Manager Module
Gerencia configurações da aplicação
"""

import json
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv
import os
import logging

logger = logging.getLogger(__name__)


class ConfigManager:
    """Gerencia configurações da aplicação"""
    
    DEFAULT_CONFIG = {
        'audio': {
            'sample_rate': 16000,
            'channels': 1,
            'chunk_size': 1024,
            'device_id': None,
        },
        'stt': {
            'provider': 'local-whisper',
            'language': 'pt',
            'model_name': 'base',
        },
        'meeting': {
            'title': 'Meeting',
            'save_raw_audio': True,
            'save_transcript': True,
        },
        'ui': {
            'theme': 'light',
            'auto_scroll': True,
            'show_levels': True,
        },
        'storage': {
            'base_dir': './recordings',
            'transcript_format': 'txt',
        }
    }
    
    def __init__(self, config_file: str = "config/settings.json"):
        """
        Inicializa gerenciador de configurações
        
        Args:
            config_file: Caminho do arquivo de configuração
        """
        self.config_file = Path(config_file)
        self.config = self.DEFAULT_CONFIG.copy()
        self.load_config()
        self.load_env_variables()
    
    def load_config(self) -> None:
        """Carrega configurações do arquivo JSON"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    loaded = json.load(f)
                    self._deep_update(self.config, loaded)
                logger.info(f"Configurações carregadas de {self.config_file}")
            except Exception as e:
                logger.error(f"Erro ao carregar configuração: {e}")
        else:
            logger.info("Arquivo de configuração não encontrado, usando padrões")
    
    def load_env_variables(self) -> None:
        """Carrega variáveis do arquivo .env"""
        load_dotenv()
        
        # Modelo STT local (padrão: base)
        if os.getenv('STT_MODEL_NAME'):
            self.set('stt.model_name', os.getenv('STT_MODEL_NAME'))
        
        # Carregar outras configurações do .env
        if os.getenv('SAMPLE_RATE'):
            self.set('audio.sample_rate', int(os.getenv('SAMPLE_RATE')))
        
        if os.getenv('CHANNELS'):
            self.set('audio.channels', int(os.getenv('CHANNELS')))
        
        if os.getenv('LANGUAGE'):
            self.set('stt.language', os.getenv('LANGUAGE'))
        
        if os.getenv('RECORDINGS_DIR'):
            self.set('storage.base_dir', os.getenv('RECORDINGS_DIR'))
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Obtém valor de configuração (suporta notação com pontos)
        
        Args:
            key: Chave da configuração (ex: 'audio.sample_rate')
            default: Valor padrão se não encontrar
            
        Returns:
            Valor da configuração
        """
        keys = key.split('.')
        value = self.config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key: str, value: Any) -> None:
        """
        Define valor de configuração (suporta notação com pontos)
        
        Args:
            key: Chave da configuração (ex: 'audio.sample_rate')
            value: Valor a definir
        """
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
        logger.info(f"Configuração definida: {key} = {value}")
    
    def save_config(self) -> bool:
        """
        Salva configurações em arquivo JSON
        
        Returns:
            True se salvou com sucesso
        """
        try:
            self.config_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            
            logger.info(f"Configurações salvas em {self.config_file}")
            return True
        except Exception as e:
            logger.error(f"Erro ao salvar configuração: {e}")
            return False
    
    def get_all(self) -> Dict:
        """Retorna todas as configurações"""
        return self.config.copy()
    
    def reset_to_defaults(self) -> None:
        """Reseta configurações para padrões"""
        self.config = self.DEFAULT_CONFIG.copy()
        logger.info("Configurações resetadas para padrão")
    
    @staticmethod
    def _deep_update(target: Dict, source: Dict) -> None:
        """Atualiza dicionário recursivamente"""
        for key, value in source.items():
            if isinstance(value, dict) and key in target:
                ConfigManager._deep_update(target[key], value)
            else:
                target[key] = value
