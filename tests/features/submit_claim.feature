Feature: Submit a Claim via Web Form
  As a logged-in member
  I want to fill out a simple claim form
  So that I can submit a claim without calling a 1-800 number

  Scenario: Member submits a valid claim
    Given I am logged in as "jane@example.com"
    When I POST to /claims with valid claim data
    Then I receive a 201 response
    And the response contains a claim_id starting with "CLM-"
    And the claim status is "Pending Review"

  Scenario: Submission is rejected when required fields are missing
    Given I am logged in as "jane@example.com"
    When I POST to /claims without the date_of_service field
    Then I receive a 422 response

  Scenario: Member views their submitted claims
    Given I am logged in as "jane@example.com"
    And I have 2 existing claims in storage
    When I GET /claims
    Then I receive a 200 response
    And the response contains 2 claims
