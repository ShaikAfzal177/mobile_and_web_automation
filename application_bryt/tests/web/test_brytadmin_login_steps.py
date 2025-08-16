import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.payload_builder import generate_random_teacher_data

scenarios('../features/brytadmin_login.feature')


@given("the user is on the Bryt login page")
def open_login(admin_page):
    admin_page["login"].load()

@when("the user selects Bryt account login")
def select_bryt_login(admin_page):
    admin_page["login"].click_bryt_account_login()

@when("the user enters valid credentials")
def enter_credentials(admin_page):
    admin_page["login"].enter_username("afzal@bryt.in")     # Replace with valid phone/email
    admin_page["login"].enter_password("Afreen177@")  # Replace with valid password

@when("the user should be redirected to the dashboard")
def check_dashboard(admin_page):
    WebDriverWait(admin_page["driver"], 20).until(
        EC.url_contains("/dashboard")
    )
    assert "/dashboard" in admin_page["driver"].current_url

@when(parsers.parse('the user opens the school dropdown from the top right corner scrolls and selects "{school_name}" from the list'))
def click_to_select_school(admin_page, school_name):
    admin_page["dashboard"].select_school(school_name)

@when(parsers.parse('the user clicks on "{teachers_tab}" from the left menu'))
def step_click_teachers_menu(admin_page,teachers_tab):
    admin_page["dashboard"].click_menu_option(teachers_tab)

@when('the user waits until "Add Teacher" button is visible And the user clicks the "Add Teacher" button')
def step_wait_for_add_teacher(admin_page):
   admin_page["teacher"].wait_and_click_add_teacher()

@when("the user fills in teacher details")
def step_fill_teacher_details(admin_page,teacher_user):
    user=generate_random_teacher_data()
    teacher_user.update(user)
    admin_page["teacher"].fill_teacher_form(user)

@then("the teacher should be created successfully")
def step_verify_teacher_created(admin_page, teacher_user):
    admin_page["teacher"].verify_teacher_created(teacher_user["friendly_name"])