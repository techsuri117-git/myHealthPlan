Feature: AI Agent with Tools
  As a logged-in member
  I want to ask the AI agent questions about my claims and coverage
  So that the agent uses real data tools to give me accurate answers

  Scenario: Member checks claim status
    Given I am logged in as "jane@example.com"
    When I ask the agent "What is the status of claim CLM-FE7D8B3C?"
    Then I receive a 200 response
    And the response contains an answer
    And the tools_called list includes "check_claim_status"

  Scenario: Member searches for in-network providers
    Given I am logged in as "jane@example.com"
    When I ask the agent "Find cardiologists in Austin TX"
    Then I receive a 200 response
    And the response contains an answer
    And the tools_called list includes "search_providers"

  Scenario: Member asks about coverage
    Given I am logged in as "jane@example.com"
    When I ask the agent "Is physical therapy covered under my plan?"
    Then I receive a 200 response
    And the response contains an answer
    And the tools_called list includes "check_coverage"

  Scenario: Agent answers general question without tools
    Given I am logged in as "jane@example.com"
    When I ask the agent "What documents do I need to file a claim?"
    Then I receive a 200 response
    And the response contains an answer
