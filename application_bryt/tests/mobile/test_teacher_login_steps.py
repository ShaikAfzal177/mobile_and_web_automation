import pytest
from pytest_bdd import given, when, then, scenarios, parsers

# pytestmark = pytest.mark.order(1)

scenarios('../features/bryt_teacher_login.feature')

@given("the Teacher app is launched")
def launch_app(bryt_teacher_pages):
    pass

@given("notification permission is allowed")
def allow_notifications(bryt_teacher_pages):
    bryt_teacher_pages["login"].allow_notification_if_prompted()

@when(parsers.parse('user enters mobile number "{number}" and submits'))
def enter_mobile(bryt_teacher_pages, number):
    bryt_teacher_pages["login"].enter_mobile_number(number)

@when(parsers.parse('user enters OTP "{otp}"'))
def enter_otp(bryt_teacher_pages, otp):
    bryt_teacher_pages["login"].enter_otp(otp)

@when("Tara popup is handled and Next is clicked")
def handle_tara_popup(bryt_teacher_pages):
    bryt_teacher_pages["login"].wait_for_and_click_tara_next()

@when("user enables mode access for Bryt app")
def enable_mode_access(bryt_teacher_pages):
    bryt_teacher_pages["login"].open_mode_access_settings()
    bryt_teacher_pages["login"].enable_mode_access_toggle()

@when("user confirms hearing audio")
def confirm_audio(bryt_teacher_pages):
    bryt_teacher_pages["login"].confirm_audio_test()

@when("user grants media permissions")
def allow_media_permission(bryt_teacher_pages):
    bryt_teacher_pages["login"].allow_media_permissions()

@then("the personalized account screen is shown")
def check_personalized_screen(bryt_teacher_pages):
    assert bryt_teacher_pages["login"].is_personalized_screen_displayed()

@then("user clicks next to reach the home page")
def finish_onboarding(bryt_teacher_pages):
    bryt_teacher_pages["login"].click_next_to_home()
    assert bryt_teacher_pages["login"].is_home_page_loaded()

@when("user navigates to Scheduler tab")
def navigate_to_scheduler_tab(bryt_teacher_pages):
    bryt_teacher_pages["schedule"].navigate_to_scheduler()

@then("Scheduler content is displayed")
def validate_scheduler_content(bryt_teacher_pages):
    assert bryt_teacher_pages["schedule"].is_scheduler_tab_displayed()