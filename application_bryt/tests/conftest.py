# Merged code for both UI and mobile:

import os
import time
import pytest
import subprocess
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from appium import webdriver as appium_webdriver
from appium.options.android import UiAutomator2Options as AppiumOptions
from ..config.config_reader_moblie import ConfigReaderMobile

# Command to test browser:    pytest tests/test_homepage.py --browser=edge --html=reports/report_new.html -s -v

def pytest_addoption(parser):
    parser.addoption("--platform", action="store", default="web", help="Execution platform: web or mobile")
    parser.addoption("--browser", action="store", default="chrome", help="Browser for web: chrome/firefox/edge")
    parser.addoption("--headless", action="store", default="false", help="Run in headless mode: true/false")
    parser.addoption("--env", action="store", default="STAGE", help="Environment: DEV/STAGE/PROD")

# Setup mobile emulator + Appium only if platform is mobile
@pytest.fixture(scope="session", autouse=True)
def setup_mobile_env(request):
    if request.config.getoption("--platform") != "mobile":
        yield
        return

    avd_name = "Afzal"  # Replace with your actual AVD name
    emulator_port = "emulator-5554"

    print(f"🚀 Starting emulator: {avd_name}")
    subprocess.Popen(f'emulator -avd {avd_name}', shell=True)

    print("Waiting for emulator to boot...")
    booted = False
    while not booted:
        result = subprocess.getoutput("adb shell getprop sys.boot_completed")
        if result.strip() == '1':
            booted = True
        else:
            time.sleep(3)
    print("✅ Emulator booted successfully.")

    print("🚀 Starting Appium server...")
    # --- Added: Create reports folder & timestamped log ---
    os.makedirs("reports", exist_ok=True)
    log_timestamp = str(int(time.time() * 1000))
    appium_log_path = os.path.join("reports", f"{log_timestamp}_appium.log")
    appium_log = open(appium_log_path, "w")
    # ------------------------------------------------------
    # appium_log = open("appium.log", "w")

    appium_path = r"C:\Users\Afzal Shaik\AppData\Roaming\npm\appium.cmd"
    appium_process = subprocess.Popen(
        [appium_path, "--port", "4723"],
        stdout=appium_log,
        stderr=appium_log,
        start_new_session=True
    )
    time.sleep(20)
    print(f"✅ Appium server started. Log: {appium_log_path}")
    yield

    print("🛑 Stopping Appium server...")
    appium_process.terminate()
    appium_process.wait()
    print("✅ Appium server stopped.")

    print("🛑 Stopping emulator...")
    subprocess.run(f"adb -s {emulator_port} emu kill", shell=True)
    print("✅ Emulator stopped.")

# Fixture for mobile driver
@pytest.fixture(scope="function")
def mobile_driver(request):
    cfg = ConfigReaderMobile()
    env = request.config.getoption("--env")
    caps = cfg.get_env_caps(env)

    # os.environ["PYTEST_ENV"] = env
    options = AppiumOptions()
    options.load_capabilities(caps)
    driver = appium_webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver
    driver.quit()


# Fixture for web driver
@pytest.fixture(scope='function')
def web_driver(request):
    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless").lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless == "true":
            options.add_argument('--headless=new')
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless == "true":
            options.add_argument('--headless')
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        if headless == "true":
            options.add_argument('--headless=new')
        driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()), options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.maximize_window()
    if request.cls is not None:
        request.cls.driver = driver
    yield driver
    driver.quit()

# Unified driver fixture - switch based on platform
@pytest.fixture(scope="function")
def driver(request):
    platform = request.config.getoption("--platform").lower()
    if platform == "mobile":
        request.getfixturevalue("setup_mobile_env")
        return request.getfixturevalue("mobile_driver")
    return request.getfixturevalue("web_driver")

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Capture screenshots on test failure."""
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        # Access the 'driver' fixture from the test
        driver = item.funcargs.get("driver")
        if driver:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshot_dir, f"{item.name}_{timestamp}.png")
            driver.save_screenshot(screenshot_path)


# ------------------
# @By Afzal
# when performing tests for 2 differance mobile application testing for at that time we can enable these below functions.

# @pytest.fixture(scope="session")
# def mob_teacher_driver():
#     options = AppiumOptions()
#     options.load_capabilities({
#         "platformName": "Android",
#         "appium:automationName": "uiautomator2",
#         "appium:deviceName": "Afzal",
#         "appium:appPackage": "com.bryt.learning.teacher.brytapp",
#         "appium:appActivity": "com.bryt.learning.teacher.brytapp.MainActivity",
#         "appium:newCommandTimeout": 3600,
#         "appium:ensureWebviewsHavePages": True,
#         "appium:nativeWebScreenshot": True,
#         "appium:connectHardwareKeyboard": True
#     })
#
#     driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
#     yield driver
#     driver.quit()
#
# @pytest.fixture(scope="session")
# def mob_school_driver():
#     options = AppiumOptions()
#     options.load_capabilities({
#         "platformName": "Android",
#         "appium:automationName": "uiautomator2",
#         "appium:deviceName": "Afzal",
#         "appium:appPackage": "com.bryt.learning.schoolleader.brytapp",
#         "appium:appActivity": "com.bryt.learning.schoolleader.brytapp.MainActivity",
#         "appium:newCommandTimeout": 3600,
#         "appium:ensureWebviewsHavePages": True,
#         "appium:nativeWebScreenshot": True,
#         "appium:connectHardwareKeyboard": True
#     })
#
#     driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
#     yield driver
#     driver.quit()
