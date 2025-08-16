import os
import time
import configparser
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ..config.config_reader_web import ConfigReaderWeb

class SeleniumHelper:

    def __init__(self, driver):
        self.driver = driver

    def verify_element_and_click(self, locator, timeout=30, by=By.XPATH):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((by, locator))
            ).click()
        except Exception as e:
            print(f"Failed to click the element: {e}")

    def user_input_text(self, locator, text, timeout=10, by=By.XPATH):
        WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((by, locator))).send_keys(text)

    def user_clicks(self, by_locator):
        """Click an element when it becomes clickable."""
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(by_locator)).click()

    def scroll_into_view(self, by_locator):
        """Scroll the page until the element is in view."""
        element = self.driver.find_element(*by_locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def scroll_down(self, pixels):
        """Scroll down by a specified number of pixels."""
        self.driver.execute_script(f"window.scrollBy(0, {pixels});")

    def scroll_to_element(self, locator, offset=100, locator_type=By.XPATH, wait=4):
        try:
            element = self.driver.find_element(locator_type, locator)
            y_position = element.location['y']
            self.driver.execute_script(f"window.scrollTo(0, {y_position - offset});")
            time.sleep(wait)
        except Exception as e:
            print(f"Failed to scroll to element: {e}")

    def clear_input_field(self, by, locator):
        WebDriverWait(self.driver, 30).until(EC.visibility_of_element_located((by, locator))).clear()

    def navigate_to_previous_page(self):
        self.driver.execute_script("window.history.go(-1)")

    def user_find_element(self, locator, timeout=15, by=By.XPATH):
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located((by, locator))
        )
        return self.driver.find_element(by, locator)

    def get_text_by_xpath(self, xpath, by=By.XPATH):
        try:
            element = self.driver.find_element(by, xpath)
            return element.text
        except Exception as e:
            print(f"Error while retrieving text: {e}")
            return None

    def get_text_by_id(self, element_id):
        try:
            element = self.driver.find_element(By.ID, element_id)
            return element.get_attribute('value')
        except Exception as e:
            print(f"Error while retrieving value: {e}")
            return None

    def switch_to_base_tab(self):
        try:
            self.driver.switch_to.window(self.driver.window_handles[0])
            self.driver.refresh()
        except Exception as e:
            print(f"Error while switching to base tab or refreshing: {e}")

    def switch_to_new_tab(self):
        try:
            self.driver.switch_to.window(self.driver.window_handles[1])
            self.driver.refresh()
        except Exception as e:
            print(f"Error while switching to base tab or refreshing: {e}")

    def return_current_tab(self):
        try:
            return self.driver.window_handles[0]
        except Exception as e:
            print(f"Error getting current tab handle: {e}")
            return None

    def verify_element_on_load(self, locator, timeout=30, by=By.XPATH):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((by, locator))
            )
            return True
        except Exception as e:
            print(f"Element not found: {e}")
            return False

    def get_text(self, locator, timeout=15, by=By.XPATH):
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located((by, locator))
        )
        return self.driver.find_element(by, locator).text

    def verify_text_on_page(self, text):
        try:
            self.driver.wait_until_page_contains(text)
        except Exception as e:
            print(e)
            return False
        return True

    def switch_to_last_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def get_all_texts_for_elements(self, locator):
        elements = self.driver.find_elements(locator)
        return [element.text for element in elements]

    def input_text(self, locator, data, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            self.driver.find_element(locator).send_keys(data)
        except Exception as e:
            print(f"Failed to send keys to element {locator}: {e}")

    def mouse_over_to_element(self, locator, wait=4, locator_type=By.XPATH):
        try:
            element = self.driver.find_element(locator_type, locator)
            ActionChains(self.driver).move_to_element(element).perform()
            time.sleep(wait)
        except Exception as e:
            print(f"Mouse-over failed: {e}")

    def user_get_title(self):
        return self.driver.title

    def get_config_data(data, section='default', file_name='config'):
        config = configparser.ConfigParser()
        config_path = os.path.join(os.path.dirname(__file__), f'../config/{file_name}.ini')
        print("Reading config from:", config_path)
        read_files = config.read(config_path)

        if not read_files:
            raise FileNotFoundError(f"not able to read config file at: {config_path}")

        result = config.get(f"{section}", f"{data}").strip('"')
        print("result:", result)

    def switch_window(self):
        """
        """
        wait = WebDriverWait(self.driver, 10)
        original_window = self.driver.current_window_handle
        assert len(self.driver.window_handles) == 1
        self.driver.find_element(By.LINK_TEXT, "new window").click()

        wait.until(EC.number_of_windows_to_be(2))

        for window_handle in self.driver.window_handles:
            if window_handle != original_window:
                self.driver.switch_to.window(window_handle)
                break

        wait.until(EC.title_is("SeleniumHQ Browser Automation"))

    def navigate_to_url(self, request=None, external_input_url=None):
        if external_input_url:
            print(f"external input URL: {external_input_url}")
            self.driver.get(external_input_url)
            return

        section = request.config.getoption("--env")
        print("[INFO] : [HERE IS THE CURRENT SECTION FOR URL]", section)
        config_reader = ConfigReaderWeb()
        url = config_reader.get(section, "url")
        print(f"Launching URL from 'config.ini', ENV:{section}, URL:{url}")
        self.driver.get(url)

    def maximize_browser(self):
        self.driver.maximize_window()
