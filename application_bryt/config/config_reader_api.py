import configparser
import os

class ConfigReaderAPI:

    def __init__(self, config_file="config/config_api.ini"):
        self.config = configparser.ConfigParser()
        config_path = os.path.join(os.path.dirname(__file__), "..", config_file)
        config_path = os.path.abspath(config_path)
        self.config.read(config_path)
        print("Loaded config sections:", self.config.sections())

    def get(self, section, key):
        return self.config.get(section, key)

    def get_api_base_url(self):
        return self.get('API', 'base_url')

    def get_auth_token(self):
        return self.get("API", "auth_token")
