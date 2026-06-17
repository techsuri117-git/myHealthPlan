Feature: Check Claim Status
  # TEACHES: FastAPI GET endpoint, DynamoDB read, React dashboard data fetching
  #
  # What you'll build:
  #   React dashboard  →  GET /claims/{claim_id}  →  FastAPI  →  DynamoDB get_item  →  return status
  #
  As a logged-in member
  I want to see the current status of my claim
  So that I don't have to call anyone to find out what's happening

  Scenario: Member views a claim in "Pending Review"
    Given I am logged in and have claim "CLM-20260520-00001"
    When I GET /claims/CLM-20260520-00001
    Then I receive a 200 response
    And the response shows:
      | Field           | Value               |
      | claim_id        | CLM-20260520-00001  |
      | status          | Pending Review      |
      | claim_type      | Medical             |
      | billed_amount   | 250.00              |
      | submitted_at    | 2026-05-20T10:00:00Z|

  Scenario: Member views an approved claim with payment info
    Given claim "CLM-20260415-00002" has been approved
    When I GET /claims/CLM-20260415-00002
    Then the response shows status "Approved"
    And the response includes "approved_amount" and "payment_date"

  Scenario: Member cannot view another member's claim
    Given I am logged in as member "MEM-001"
    And claim "CLM-20260520-00999" belongs to member "MEM-002"
    When I GET /claims/CLM-20260520-00999
    Then I receive a 404 response
