import json
import os
from project.utils.logger import logger

class ConfigManager:
    """Gerencia as configurações locais do usuário em JSON."""
    
    def __init__(self, config_file: str = "settings.json"):
        self.config_file = config_file
        self.default_config = {
            "theme": "dark",
            "last_folder": "",
            "last_voice": "pt-BR-AntonioNeural",
            "language": "pt-BR",
            "output_format": "mp3",
            "volume": "+0%",
            "rate": "+0%"
        }
        self.config = self.load_config()

    def load_config(self) -> dict:
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Erro ao carregar configurações: {e}")
        return self.default_config

    def save_config(self, key: str, value: any):
        self.config[key] = value
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            logger.error(f"Erro ao salvar configurações: {e}")
            
    def get(self, key: str) -> any:
        return self.config.get(key, self.default_config.get(key))