Feature: Submit a Claim via Web Form
  # TEACHES: FastAPI POST endpoint, Pydantic validation, DynamoDB write, AWS Lambda
  #
  # What you'll build:
  #   React form  →  POST /claims  →  FastAPI handler  →  DynamoDB put_item  →  return claim ID
  #
  As a logged-in member
  I want to fill out a simple claim form
  So that I can submit a claim without calling a 1-800 number

  Scenario: Member submits a valid claim
    Given I am logged in as member "MEM-001"
    When I POST to /claims with:
      | Field           | Value               |
      | claim_type      | Medical             |
      | date_of_service | 2026-05-20          |
      | provider_name   | Dr. Sarah Williams  |
      | billed_amount   | 250.00              |
    Then I receive a 201 response
    And the response contains a "claim_id" like "CLM-20260520-00001"
    And the claim is saved in DynamoDB with status "Pending Review"

  Scenario: Submission is rejected when required fields are missing
    Given I am logged in as member "MEM-001"
    When I POST to /claims without the "date_of_service" field
    Then I receive a 422 response
    And the error message identifies "date_of_service" as missing

  Scenario: Member views their submitted claims
    Given I am logged in as member "MEM-001" and have 2 submitted claims
    When I GET /claims
    Then I receive a 200 response
    And the response contains a list of my 2 claims with their statuses
