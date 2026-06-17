Feature: Claim Assistant Agent with Tools and MCP
  # TEACHES: Claude tool_use (function calling), @tool decorator in LangChain,
  #          MCP (Model Context Protocol) — connecting agents to external data sources,
  #          the difference between tools (code you write) vs MCP servers (plug-in data sources)
  #
  # KEY CONCEPTS explained:
  #
  #   TOOLS (you define these as Python functions):
  #     Claude can call these mid-conversation to fetch live data before answering.
  #     Example: before answering "is my doctor in-network?", Claude calls lookup_provider().
  #
  #   MCP SERVERS (plug-in external systems):
  #     MCP (Model Context Protocol) is Anthropic's open standard so agents can
  #     connect to ANY external system without custom integration code.
  #     You run an MCP server alongside your agent. Claude talks to it automatically.
  #     Example MCP servers used here:
  #       - DynamoDB MCP server  → agent reads claim/policy data directly
  #       - GitHub MCP server    → agent reads open issues and PRs
  #       - AWS CloudWatch MCP   → agent reads Lambda logs for debugging
  #
  #   HOW THEY WORK TOGETHER in this feature:
  #
  #   Member: "Is my claim CLM-001 covered under my plan?"
  #        ↓
  #   Claude thinks: "I need the claim details and policy — let me use my tools"
  #        ↓
  #   Claude calls tool: get_claim(claim_id="CLM-001")         ← via DynamoDB MCP server
  #   Claude calls tool: get_policy(member_id="MEM-001")       ← via DynamoDB MCP server
  #   Claude calls tool: check_provider_network(npi="123...")  ← Python tool you wrote
  #        ↓
  #   Claude has all the data → generates a plain-English answer for the member
  #
  As a logged-in member
  I want to ask the AI assistant questions about my claims and coverage
  So that I get instant, accurate answers backed by my real policy data

  Scenario: Member asks if a service is covered — agent uses tools to check policy
    # Tests: Claude tool_use, @tool decorated Python function, LangChain agent executor
    Given I am logged in as member "MEM-001" with policy "POL-2024-001"
    When I ask the agent: "Is a dermatology visit covered under my plan?"
    Then Claude decides to call the tool get_policy(member_id="MEM-001")
    And the tool returns the policy coverage details from DynamoDB
    And Claude reads the result and answers in plain English:
      "Yes, dermatology is covered under your Medical plan as a specialist visit.
       Your copay is $40 and your deductible of $1,000 applies first."
    And Claude does NOT hallucinate coverage details — it only states what the tool returned

  Scenario: Member asks about a claim status — agent uses MCP to read DynamoDB directly
    # Tests: MCP server connection, agent reading live data via MCP instead of REST API
    Given the DynamoDB MCP server is running and connected to the agent
    When I ask the agent: "What is the status of my claim CLM-20260520-00001?"
    Then Claude uses the DynamoDB MCP server to call get_item on the claims table
    And Claude responds with the live claim status from DynamoDB:
      "Your claim CLM-20260520-00001 is currently under Medical Review.
       It was submitted on May 20th and a decision is expected within 5 business days."
    And no REST API call to GET /claims was needed — the MCP server read DynamoDB directly

  Scenario: Agent calls multiple tools in sequence to answer a complex question
    # Tests: multi-tool orchestration — Claude decides the order of tool calls
    Given I ask the agent: "My doctor NPI is 1234567890 — will my visit be in-network?"
    Then Claude calls check_provider_network(npi="1234567890") first
    And then calls get_policy(member_id="MEM-001") to check in-network benefit levels
    And combines both results to answer:
      "Dr. Sarah Williams (NPI 1234567890) is in-network under your plan.
       In-network office visits are covered at 80% after your deductible."
    And the two tool calls and their results are visible in the LangSmith trace

  Scenario: Agent uses GitHub MCP server to check known issues before answering
    # Tests: MCP connecting to a non-AWS external system (GitHub)
    Given the GitHub MCP server is connected to the myHealthPlan repository
    When I ask the agent: "Why is the portal showing an error when I submit a claim?"
    Then Claude uses the GitHub MCP server to search open issues for "claim submission error"
    And finds a matching open issue: "Issue #42 — Claim form 500 error when CPT code is empty"
    And responds: "We are aware of a bug (Issue #42) affecting claim submission when CPT code is blank.
                   A fix is in progress. As a workaround, please enter your CPT code before submitting."
    And Claude cites the issue number so the member can follow up if needed

  Scenario: Agent gracefully handles a tool returning no data
    # Tests: error handling when tools return empty results — agent does not hallucinate
    Given I ask the agent: "What is the status of claim CLM-FAKE-99999?"
    When Claude calls get_claim(claim_id="CLM-FAKE-99999")
    And the DynamoDB MCP server returns no record found
    Then Claude responds honestly: "I couldn't find a claim with ID CLM-FAKE-99999 in your account.
         Please double-check the claim ID on your dashboard."
    And Claude does NOT invent a status or make up claim details
