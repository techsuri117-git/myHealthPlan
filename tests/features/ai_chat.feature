Feature: Submit a Claim via AI Chat Agent
  As a logged-in member
  I want to describe my claim to an AI agent
  So that the agent collects the details and submits the claim for me

  Scenario: Member starts a chat session
    Given I am logged in as "jane@example.com"
    When I POST to /chat/sessions
    Then I receive a 201 response
    And the response contains a session_id
    And the response contains a greeting message

  Scenario: Agent extracts claim fields from natural language
    Given I am logged in as "jane@example.com"
    And I have an active chat session
    When I send the message "I saw Dr. Williams on May 20th for a sinus infection, the bill was $250"
    Then I receive a 200 response
    And the agent asks a follow-up question

  Scenario: Agent submits claim after member confirms
    Given I am logged in as "jane@example.com"
    And I have a session with all fields collected and status confirming
    When I send the message "Yes, submit it"
    Then I receive a 200 response
    And the response contains a claim_id
    And the chat_status is "completed"

  Scenario: Agent asks clarifying question for vague message
    Given I am logged in as "jane@example.com"
    And I have an active chat session
    When I send the message "I had some tests done"
    Then I receive a 200 response
    And the chat_status is "collecting"
    And the response contains a question mark
