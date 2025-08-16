
import configparser
import os

class ConfigReaderWeb:

    def __init__(self, config_file="config/config_web.ini"):
        self.config = configparser.ConfigParser()
        config_path = os.path.join(os.getcwd(), config_file)
        self.config.read(config_path)

    def get(self, section, key):
        return self.config.get(section, key)

    def get_base_url(self):
        return self.get('STAGE', 'base_url')

    def get_username(self):
        return self.get('STAGE', 'username')

    def get_password(self):
        return self.get('STAGE', 'password')

    def get_dashboard_title(self):
        return self.get('STAGE', 'dashboard_title')
