Feature: Bryt School App Login and Onboarding

  Scenario: Successful login and onboarding to home page
    Given the School app is launched
    And notification permission is allowed
    When user enters mobile number "4433221100" and submits
    And user enters OTP "123456"
    Then the Review Profile Details screen is shown
    And user clicks Continue to reach the home page

  Scenario: Open School&Classes&Chat tabs
    Then user able to click School&Classes$Chat tabs
