Feature: Bryt Teacher App Login and Onboarding

  Scenario: Successful login and onboarding to home page
    Given the Teacher app is launched
    And notification permission is allowed
    When user enters mobile number "4433221100" and submits
    And user enters OTP "123456"
    And Tara popup is handled and Next is clicked
    And user enables mode access for Bryt app
    And user confirms hearing audio
    And user grants media permissions
    Then the personalized account screen is shown
    And user clicks next to reach the home page

  Scenario: Open Scheduler tab
    Given the Teacher app is launched
    When user navigates to Scheduler tab
    Then Scheduler content is displayed