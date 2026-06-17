Feature: React Login Page
  # TEACHES: React components, useState, fetch API, JWT storage, CORS
  #
  # What you'll build:
  #   A simple React login form that talks to the FastAPI backend
  #
  As a health insurance member
  I want a login page in my browser
  So that I can sign in and see my claims

  Scenario: Member sees the login form
    Given I open the app in a browser
    Then I see a form with email field, password field, and a Login button

  Scenario: Successful login redirects to claims page
    Given I am on the login page
    When I enter email "jane@example.com" and password "secret"
    And I click the Login button
    Then I see the claims page with a welcome message
    And a Logout button is visible

  Scenario: Wrong password shows an error message
    Given I am on the login page
    When I enter email "jane@example.com" and password "wrongpassword"
    And I click the Login button
    Then I see the error message "Invalid credentials"
    And I remain on the login page

  Scenario: Logout returns to login page
    Given I am on the claims page
    When I click the Logout button
    Then I am back on the login page
    And the token is removed from storage
