import json
import os

class ConfigLoader:
    """
    Centralized loader for environment-specific configurations.
    """
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        self.config_dir = os.path.join(self.base_dir, 'config')
        
    def load_json(self, filename):
        path = os.path.join(self.config_dir, filename)
        try:
            with open(path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def get_thresholds(self):
        return self.load_json('config.json').get('thresholds', {})

    def get_rules(self):
        return self.load_json('rules.json').get('validation_rules', [])

# Global config instance
config_loader = ConfigLoader()
