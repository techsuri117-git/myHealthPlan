# myHealthPlan Project

## Project Purpose
AI-native health insurance platform — personal learning project.

## Tech Stack
- Python 3.11.9 (pyenv ai-shared)
- Anthropic Claude SDK
- Claude Agent SDK
- LangGraph for pipeline orchestration
- LangChain Anthropic
- LangSmith for observability
- AWS (boto3, CDK, CLI)
- Terraform for IaC

## Compliance Requirements
- HIPAA compliant (PHI data protection)
- SOC 2 Type II
- State DOI regulations

## Project Structure
- src/          → application code
- tests/        → test files
- docs/         → documentation

## Key Conventions
- Always use ai-shared pyenv environment
- Never commit .env file
- All AI pipelines must maintain audit trail
- Use LangSmith for all agent tracing