
from ...pageobject.base_page_web import BasePageWeb

class AdminLoginPage(BasePageWeb):

    bryt_login_btn= "//a[@href='/accounts/google/login/?method=js_sdk']"
    username_input = "//input[@name='identifier']"
    username_next_btn ="//button/span[contains(text(), 'Next')]"
    password_input = "//input[@type='password']"
    password_next_btn ="//button/span[contains(text(), 'Next')]"

    def load(self, url):
        self.driver.get(url)
        # self.driver.get("https://staging.bryt.in/phone-auth")

    def click_bryt_account_login(self):
        self.selenium_helper.verify_element_and_click(self.bryt_login_btn)

    def enter_username(self, username):
        self.selenium_helper.user_input_text(self.username_input, username)
        self.selenium_helper.verify_element_and_click(self.username_next_btn)

    def enter_password(self, password):
        self.selenium_helper.user_input_text(self.password_input, password)
        self.selenium_helper.verify_element_and_click(self.password_next_btn)

