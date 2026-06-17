Feature: Agentic Deployment with LangGraph + Claude
  # TEACHES: LangGraph conditional edges, Claude as decision-maker, tool use in agents,
  #          agentic loops, rollback logic, GitHub Actions as the trigger only
  #
  # Key idea: instead of a dumb script that runs steps 1-2-3-4 and stops on error,
  # a LangGraph agent REASONS about each step — it can retry, fix, or rollback.
  #
  # LangGraph pipeline for deployment:
  #
  #   [GitHub push triggers GitHub Actions]
  #        ↓
  #   GitHub Actions runs ONE command: python deploy_agent.py
  #        ↓
  #   [LangGraph Deploy Agent takes over]
  #
  #   test_node      — runs pytest, captures output
  #        ↓ (tests pass?)
  #        ├── NO  → diagnose_node → Claude reads failure, posts GitHub comment, STOP
  #        └── YES → build_node
  #                      ↓
  #                  deploy_node  — packages + pushes to AWS Lambda
  #                      ↓
  #                  verify_node  — hits /health endpoint, checks CloudWatch
  #                      ↓ (healthy?)
  #                      ├── NO  → rollback_node → restore previous Lambda version
  #                      └── YES → notify_node   → post success summary to GitHub
  #
  # Tools the agent uses (Claude decides when to call each one):
  #   run_tests()         — shell: pytest tests/ --json-report
  #   build_package()     — shell: zip -r lambda.zip src/
  #   deploy_lambda()     — AWS SDK: lambda.update_function_code()
  #   health_check()      — HTTP GET {api_url}/health
  #   rollback_lambda()   — AWS SDK: lambda.publish_version() + alias update
  #   post_github_comment() — GitHub API: POST /repos/.../issues/.../comments
  #
  As a developer
  I want an AI agent to manage the deployment process
  So that it can reason about failures and recover automatically instead of just failing

  Scenario: Agent runs tests, builds, deploys, and verifies successfully
    # Tests: full happy-path LangGraph run, all nodes execute in sequence
    Given a code change is pushed to the "main" branch
    When GitHub Actions triggers "python deploy_agent.py"
    Then the LangGraph deploy agent starts and executes nodes in this order:
      | Node          | What it does                                      |
      | test_node     | Runs pytest, all tests pass                       |
      | build_node    | Packages the FastAPI app into a Lambda zip        |
      | deploy_node   | Uploads zip to AWS Lambda via boto3               |
      | verify_node   | Calls GET /health and gets 200 OK                 |
      | notify_node   | Posts a success comment on the GitHub commit      |
    And the deployed Lambda serves the new code within 60 seconds

  Scenario: Agent diagnoses a test failure and posts an explanation to GitHub
    # Tests: conditional edge (test_node → diagnose_node), Claude reasoning over output
    Given the pushed code has a failing pytest test
    When the LangGraph agent runs test_node and tests fail
    Then the agent takes the "failure" edge to diagnose_node
    And Claude reads the pytest output and generates a plain-English summary:
      """
      Tests failed in test_claim_submission.py::test_missing_date_field.
      The Pydantic model no longer marks date_of_service as required.
      Fix: add `date_of_service: date` back to the ClaimRequest model.
      """
    And that summary is posted as a comment on the GitHub commit
    And deploy_node is NEVER reached (old Lambda version stays live)

  Scenario: Agent rolls back automatically when health check fails after deploy
    # Tests: conditional edge (verify_node → rollback_node), rollback tool call
    Given the code deploys successfully to Lambda
    But the health check GET /health returns 500 (the new code has a runtime error)
    When verify_node detects the failure
    Then the agent takes the "unhealthy" edge to rollback_node
    And rollback_node calls rollback_lambda() to restore the previous Lambda version
    And the agent posts a GitHub comment: "Deploy rolled back — health check failed after deploy. Previous version restored."
    And GET /health returns 200 again within 30 seconds

  Scenario: Agent state is visible in LangSmith for every deployment run
    # Tests: LangSmith tracing for DevOps pipelines, not just chat agents
    Given the deploy agent runs (success or failure)
    Then a LangSmith trace is created tagged with: git_sha, branch, environment
    And each node (test, build, deploy, verify) appears as a child span with its tool call and output
    And the trace is viewable so you can debug exactly what the agent did and why
