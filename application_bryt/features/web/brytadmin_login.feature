Feature: Bryt Admin Login

  Scenario: Create a teacher for Afzal School
    Given the user is on the Bryt login page
    When the user selects Bryt account login
    And the user enters valid credentials
    And the user should be redirected to the dashboard
    And the user opens the school dropdown from the top right corner scrolls and selects "Afzal School" from the list
    And the user clicks on "Teachers" from the left menu
    And the user waits until "Add Teacher" button is visible And the user clicks the "Add Teacher" button
    And the user fills in teacher details
    Then the teacher should be created successfully
