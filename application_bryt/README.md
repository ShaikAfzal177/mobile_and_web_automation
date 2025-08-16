# Pytest Automation Framework

A scalable test automation framework using **Pytest**, designed for testing **Web**, **Mobile**, and **API** layers. Built with modular design and best practices like Page Object Model (POM), reusable fixtures, and centralized configuration.

---

## Supported Test Types

- ✅ **Web UI Testing** (Selenium)
- ✅ **Mobile App Testing** (Appium)
- ✅ **API Testing** (Requests)

---

## 📁 Project Structure

```text
application-bryt/
│
├── apps/                            # Mobile application APKs for testing
│   ├── BRYT-Teacher-July15-2025.apk
│   └── BRYT_School.apk
│
├── config/                          # Configuration files for environments/platforms
│   ├── config_api.ini
│   ├── config_mobile.ini
│   ├── config_web.ini
│   ├── config_reader.py
│   ├── config_reader_api.py
│   ├── config_reader_moblie.py
│   └── __init__.py
│
├── features/                        # BDD feature files in Gherkin syntax
│   ├── api/
│   │   └── test.feature
│   ├── integration/
│   │   └── test.feature
│   ├── mobile/
│   │   ├── bryt_school_login.feature
│   │   ├── bryt_teacher_login.feature
│   │   ├── mobile.feature
│   │   └── schedule.feature
│   └── web/
│       ├── brytadmin_login.feature
│       └── hometest.feature
│
├── pageobject/                      # Page Object Model classes (Web & Mobile)
│   ├── base_page.py
│   ├── base_page_mobile.py
│   └── __init__.py
│
├── tests/                           # Pytest test cases for each platform
│   ├── test_web_login.py
│   ├── test_mobile_schedule.py
│   └── test_api_login.py
│
├── test_data/                       # External test data (JSON, Excel, etc.)
│   └── users.csv
│
├── utilities/                       # Utility/helper classes
│   ├── selenium_helper.py
│   ├── appium_helper.py
│   ├── api_utils.py
│   ├── logger.py
│   ├── data_generator.py
│   └── __init__.py
│
├── reports/                         # Generated test reports
│   └── test_report.html
│
├── screenshots/                     # Screenshots for failed test cases
│   └── test_failure_screenshot.png
│
├── .env                             # Environment variables (if needed)
├── .gitignore                       # Files/folders to ignore in version control
├── appium.log                       # Log file for Appium server execution
├── pytest.ini                       # Pytest config (CLI args, markers, etc.)
├── requirements.txt                 # List of Python dependencies
└── conftest.py                      # Global Pytest fixtures/hooks


```
---

## Getting Started

### 🔧 Install Requirements
```bash
pip install -r requirements.txt
```

🌍 Setup Environment
Configure .env file:
```
ENV=staging
PLATFORM=web
```
▶ Running Tests
Run all tests:
```
pytest --html=reports/report.html

```
📸 Reports
```
HTML reports generated in reports/

Screenshots saved in screenshots/ (for Web/Mobile)
```
✅ Best Practices
```
Use POM classes for all UI actions

Store test data separately in test_data/

Add fixtures/config in conftest.py

Keep test cases modular and maintainable
```
📌 Coming Soon
```
✅ CI/CD support with GitHub Actions or Jenkins

✅ Allure reporting
```