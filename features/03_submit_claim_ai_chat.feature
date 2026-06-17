Feature: Submit a Claim via AI Chat Agent
  # TEACHES: LangChain (LLM calls + prompt templates), LangGraph (multi-node pipeline),
  #          Claude Agent SDK (Anthropic), stateful conversation, DynamoDB session storage
  #
  # LangGraph pipeline nodes for this feature:
  #
  #   [START]
  #      ↓
  #   greeting_node   → welcomes the member, loads their name from session
  #      ↓
  #   question_node   → asks Claude: "what is the next question to ask?"
  #      ↓
  #   extract_node    → asks Claude: "extract claim fields from the member's reply"
  #      ↓
  #   (loop back to question_node until all fields are collected)
  #      ↓
  #   summary_node    → shows the member what was captured, asks to confirm
  #      ↓
  #   submit_node     → calls POST /claims, returns claim ID to member
  #      ↓
  #   [END]
  #
  As a logged-in member
  I want to describe my claim in plain English to an AI agent
  So that the agent collects the details and submits the claim for me

  Scenario: Member starts a chat session
    # Tests: LangGraph session creation, greeting_node, DynamoDB session write
    Given I am logged in as member "MEM-001"
    When I POST to /chat/sessions
    Then I receive a 201 response
    And the response contains a "session_id"
    And the agent greets me: "Hi Jane! Tell me what happened and I'll help you submit a claim."

  Scenario: Agent extracts claim details from natural language
    # Tests: extract_node using LangChain + Claude, structured output parsing
    Given I have an active chat session
    When I send the message: "I saw Dr. Williams on May 20th for a sinus infection, the bill was $250"
    Then the agent replies with a follow-up question (e.g., asks for claim type or more detail)
    And the session state in DynamoDB now contains:
      | Extracted Field | Value              |
      | provider_name   | Dr. Williams       |
      | date_of_service | 2026-05-20         |
      | billed_amount   | 250.00             |

  Scenario: Agent presents a summary and submits after member confirms
    # Tests: summary_node, confirmation handling, submit_node calling POST /claims
    Given the agent has collected all required claim fields
    When the agent shows me a summary and I reply "Yes, submit it"
    Then a claim is created via POST /claims
    And the agent replies: "Done! Your claim ID is CLM-20260520-00001. Check your dashboard for updates."
    And the chat session state is marked "Completed" in DynamoDB

  Scenario: Agent handles a vague message by asking a clarifying question
    # Tests: question_node logic — Claude decides what to ask next
    Given I have an active chat session
    When I send the message: "I had some tests done"
    Then the agent does NOT submit a claim immediately
    And the agent asks a clarifying question such as "Were these lab tests, imaging, or something else?"
