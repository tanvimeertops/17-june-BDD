Feature: Actions

Scenario: Hover over user profile
    Given I navigate to the hover page
    When I hover over user 1
    Then I should see the user name