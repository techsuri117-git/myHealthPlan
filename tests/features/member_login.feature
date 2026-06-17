Feature: Member Login
  As a health insurance member
  I want to log in with my email and password
  So that I can access my health plan information

  Scenario: Successful login
    Given I am a registered member with email "jane@example.com" and password "secret"
    When I POST to /auth/login with my credentials
    Then I should receive a 200 status code
    And the response should contain an access_token
    And the token_type should be "bearer"

  Scenario: Wrong password is rejected
    Given I am a registered member with email "jane@example.com" and password "secret"
    When I POST to /auth/login with the wrong password
    Then I should receive a 401 status code
    And the response should contain the message "Invalid credentials"

  Scenario: Protected routes require a token
    Given I am a registered member with email "jane@example.com"
    When I call GET /claims without an access token
    Then I should receive a 401 status code
    And the response should contain the message "Not authenticated"
