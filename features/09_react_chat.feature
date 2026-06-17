Feature: React Chat UI
  As a logged-in member
  I want a chat interface in the browser
  So that I can talk to the AI agent to submit claims without using Swagger

  Scenario: Member opens the Chat Assistant tab
    Given I am logged in
    When I click the "Chat Assistant" tab
    Then I see a welcome greeting from the agent
    And I see a message input box and Send button

  Scenario: Member sends a message and gets a response
    Given I have the Chat Assistant open
    When I type "I saw Dr. Smith on June 1st, the bill was $150"
    And I click Send
    Then my message appears on the right side of the chat
    And the agent's response appears on the left side
    And the input box is cleared

  Scenario: Agent asks follow-up questions until all fields are collected
    Given I have the Chat Assistant open
    When I provide claim details across multiple messages
    Then the agent asks follow-up questions for missing fields
    And all messages are visible in the chat history

  Scenario: Agent shows summary and member confirms submission
    Given all claim fields have been collected
    When the agent shows the summary and I reply "Yes"
    Then the chat shows a claim submitted confirmation
    And the input box is disabled after submission
