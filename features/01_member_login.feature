Feature: Member Login
  # TEACHES: FastAPI endpoint, JWT token, AWS Lambda cold start
  #
  # What you'll build:
  #   POST /auth/login  →  FastAPI handler  →  DynamoDB lookup  →  return JWT
  #
  As a health insurance member
  I want to log in to the portal
  So that I can submit and track my claims

  Scenario: Successful login
    Given I am a registered member with email "jane@example.com" and password "secret"
    When I POST to /auth/login with my credentials
    Then I receive a 200 response
    And the response contains an "access_token" I can use for all other requests

  Scenario: Wrong password is rejected
    Given I am a registered member with email "jane@example.com"
    When I POST to /auth/login with the wrong password
    Then I receive a 401 response
    And the response says "Invalid credentials"

  Scenario: Protected routes require a token
    When I call GET /claims without an access token
    Then I receive a 401 response
    And the response says "Not authenticated"
