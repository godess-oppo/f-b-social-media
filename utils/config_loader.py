import json
import yaml
from pathlib import Path
from typing import Dict, Any

class ConfigLoader:
    def __init__(self):
        self.config_path = Path(__file__).parent.parent / 'config'
        self.config = {}
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from multiple files"""
        try:
            # Load main config
            main_config = self._load_json(self.config_path / 'config.json')
            self.config.update(main_config)
            
            # Load API keys securely
            api_keys = self._load_json(self.config_path / 'api_keys.json')
            self.config['api_keys'] = api_keys
            
            # Load platform settings
            platform_config = self._load_yaml(self.config_path / 'platforms.yaml')
            self.config['platforms'] = platform_config
            
            return self.config
            
        except Exception as e:
            raise Exception(f"Failed to load configuration: {e}")
    
    def _load_json(self, file_path: Path) -> Dict:
        """Load JSON file"""
        if not file_path.exists():
            raise FileNotFoundError(f"Config file not found: {file_path}")
        
        with open(file_path, 'r') as f:
            return json.load(f)
    
    def _load_yaml(self, file_path: Path) -> Dict:
        """Load YAML file"""
        if not file_path.exists():
            raise FileNotFoundError(f"Config file not found: {file_path}")
        
        with open(file_path, 'r') as f:
            return yaml.safe_load(f)
    
    def get_platform_config(self, platform: str) -> Dict:
        """Get configuration for specific platform"""
        return self.config['platforms'].get(platform, {})
    
    def get_api_key(self, service: str) -> str:
        """Get API key for specific service"""
        return self.config['api_keys'].get(service, '')
