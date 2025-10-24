import yaml
import os

class ConfigLoader:
    """
    Loads configuration parameters from a YAML file safely.
    """
    def __init__(self, config_path="configuration/config.yaml"):
        self.config_path = config_path
        self.config = {}
        self.load_config()

    def load_config(self):
        if not os.path.exists(self.config_path):
            raise FileNotFoundError(f"⚠️ Config file not found: {self.config_path}")
        try:
            with open(self.config_path, "r") as f:
                self.config = yaml.safe_load(f) or {}
        except yaml.YAMLError as e:
            raise ValueError(f"❌ Error parsing YAML config: {e}")

    def get(self, section, key=None, default=None):
        """
        Fetch specific config section or key safely.
        """
        if key:
            return self.config.get(section, {}).get(key, default)
        return self.config.get(section, default)
