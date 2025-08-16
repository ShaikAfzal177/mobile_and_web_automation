import configparser
import os
# from mako.testing.config import config
from dotenv import load_dotenv

class ConfigReaderMobile:

    def __init__(self):
        load_dotenv()
        config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'config/config_mobile.ini')
        self.config = configparser.ConfigParser()
        self.config.read(config_path)

    def _get_env(self):
        """
        Reads PYTEST_ENV (set in conftest.py)
        Default: DEV
        """
        return os.getenv("PYTEST_ENV", "DEV").upper()

    # ------- From INI -------
    def get_platform_name(self, env="DEV"):
        return self.config.get(env, "platformName")

    def get_device_name(self, env="DEV"):
        return self.config.get(env, "deviceName")

    def get_app_package(self, env="DEV"):
        return self.config.get(env, "appPackage")

    def get_app_activity(self, env="DEV"):
        return self.config.get(env, "appActivity")

    # def get_app_path(self, env="DEV"):
    #     return self.config.get(env, "appPath")

    def get_timeout(self, env="DEV"):
        return int(self.config.get(env, "timeout"))

    def get_env_caps(self, env="DEV"):
        """
        Returns a full desired capabilities dictionary for the mobile driver.
        """
        return {
            "platformName": self.get_platform_name(env),
            "deviceName": self.get_device_name(env),
            "automationName": "uiautomator2",
            "appPackage": self.get_app_package(env),
            "appActivity": self.get_app_activity(env),
            # "app": self.get_app_path(env),
            "newCommandTimeout": self.get_timeout(env),
            "autoGrantPermissions": True,
            "ensureWebviewsHavePages": True,
            "nativeWebScreenshot": True,
            "connectHardwareKeyboard": True

        }

    # ------- From .env -------

    def get_mobile_number(self, env="DEV"):
        return self.config.get(env, "number")
        # return os.getenv(f"{self._get_env().lower()}_mobile_number")

    def get_otp(self, env="DEV"):
        return self.config.get(env, "otp")
        # return os.getenv(f"{self._get_env().lower()}_otp")
