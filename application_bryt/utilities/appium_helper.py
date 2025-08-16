import os
# import time
import configparser
from appium.webdriver.common.appiumby import AppiumBy
# from appium.webdriver.common.touch_action import TouchAction
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AppiumHelper:

    def __init__(self, driver):
        self.driver = driver
        # self.action = TouchAction(driver)

    def verify_element_and_click(self, locator, timeout=30, by=AppiumBy.XPATH):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((by, locator))
            ).click()
        except Exception as e:
            print(f"Failed to click the element: {e}")

    def user_input_text(self, locator, text, timeout=30, by=AppiumBy.XPATH):
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((by, locator))).send_keys(text)

    def is_element_present(self, locator, timeout=30, by=AppiumBy.XPATH):
        element = WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((by, locator)))
        return element

    def scroll_using_text(self, visible_text):
        self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text("{visible_text}"));'
        ).click()

    def user_clicks(self,locator, timeout=10, by=AppiumBy.XPATH):
        WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable((by, locator))).click()

    def get_text(self, by, locator, timeout=15):
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((by, locator)))
        return self.driver.find_element(by, locator).text

    def clear_input_field(self, by, locator, timeout=15):
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((by, locator))).clear()

    def tap_by_coordinates(self, x, y):
        self.action.tap(None, x, y).perform()

    def swipe(self, start_x, start_y, end_x, end_y, duration=800):
        self.driver.swipe(start_x, start_y, end_x, end_y, duration)

    def get_attribute(self, by, locator, attribute):
        return self.driver.find_element(by, locator).get_attribute(attribute)

    def get_element(self, by, locator, timeout=15):
        WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located((by, locator)))
        return self.driver.find_element(by, locator)

    def hide_keyboard(self):
        try:
            self.driver.hide_keyboard()
        except Exception:
            pass

    def background_app(self, seconds):
        self.driver.background_app(seconds)

    def press_back(self):
        self.driver.back()

    def long_press(self, by, locator, duration=2000):
        element = self.driver.find_element(by, locator)
        self.action.long_press(el=element, duration=duration).release().perform()

    def get_config_data(self, data, section='default', file_name='config'):
        config = configparser.ConfigParser()
        config_path = os.path.join(os.path.dirname(__file__), f'../config/{file_name}.ini')
        read_files = config.read(config_path)
        if not read_files:
            raise FileNotFoundError(f"Config file not found at: {config_path}")
        return config.get(section, data).strip('"')

    def launch_app(self):
        self.driver.launch_app()

    def close_app(self):
        self.driver.close_app()

    def reset_app(self):
        self.driver.reset()

    def lock_device(self, seconds=None):
        self.driver.lock(seconds) if seconds else self.driver.lock()

    def is_app_installed(self, bundle_id):
        return self.driver.is_app_installed(bundle_id)

    def install_app(self, path):
        self.driver.install_app(path)

    def remove_app(self, bundle_id):
        self.driver.remove_app(bundle_id)

    def terminate_app(self, bundle_id):
        self.driver.terminate_app(bundle_id)
