Feature: Validate number
  As a player of Picas y Fijas
  I want to validate that a number meets the game rules
  So that only valid numbers are accepted

  Scenario: Valid number with 4 unique digits
    Given I have a number "1234"
    When I validate the number
    Then the result should be true

  Scenario: Invalid number with less than 4 digits
    Given I have a number "123"
    When I validate the number
    Then the result should be false

  Scenario: Invalid number with more than 4 digits
    Given I have a number "12345"
    When I validate the number
    Then the result should be false

  Scenario: Invalid number with repeated digits
    Given I have a number "1123"
    When I validate the number
    Then the result should be false

  Scenario: Invalid number with letters
    Given I have a number "12ab"
    When I validate the number
    Then the result should be false

  Scenario: Invalid number with special characters
    Given I have a number "!234"
    When I validate the number
    Then the result should be false
