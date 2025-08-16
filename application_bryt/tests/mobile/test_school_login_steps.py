from pytest_bdd import given, when, then, scenarios, parsers

scenarios('../features/bryt_school_login.feature')

@given("the School app is launched")
def launch_app(bryt_school_pages):
    pass

@given("notification permission is allowed")
def allow_notifications(bryt_school_pages):
    bryt_school_pages["login"].allow_notification_if_prompted()

@when(parsers.parse('user enters mobile number "{number}" and submits'))
def enter_mobile(bryt_school_pages, number):
    bryt_school_pages["login"].enter_mobile_number(number)

@when(parsers.parse('user enters OTP "{otp}"'))
def enter_otp(bryt_school_pages, otp):
    bryt_school_pages["login"].enter_otp(otp)

@then("the Review Profile Details screen is shown")
def check_review_profile_screen(bryt_school_pages):
    assert bryt_school_pages["login"].is_review_profile_screen_displayed()

@then("user clicks Continue to reach the home page")
def finish_onboarding(bryt_school_pages):
    bryt_school_pages["login"].click_continue_to_home()
    assert bryt_school_pages["login"].is_home_page_loaded()

@then("user able to click School&Classes$Chat tabs")
def navigate_to_scheduler_tab(bryt_school_pages):
    bryt_school_pages["tabs"].navigate_to_tabs()
