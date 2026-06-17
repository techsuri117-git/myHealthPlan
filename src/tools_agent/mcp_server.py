"""
MCP server for myHealthPlan tools.

Run this as a standalone process:
    python -m src.tools_agent.mcp_server

Connect from Claude Desktop by adding to ~/Library/Application Support/Claude/claude_desktop_config.json:
{
  "mcpServers": {
    "myHealthPlan": {
      "command": "python",
      "args": ["-m", "src.tools_agent.mcp_server"],
      "cwd": "/path/to/myHealthPlan"
    }
  }
}
"""
from mcp.server.fastmcp import FastMCP
from src.tools_agent.tools import check_claim_status, search_providers, check_coverage

mcp = FastMCP("myHealthPlan-tools")


@mcp.tool()
def check_claim_status_tool(claim_id: str, member_id: str) -> dict:
    """
    Check the status of a health insurance claim.

    Args:
        claim_id:  The claim ID shown on your dashboard (e.g. CLM-FE7D8B3C)
        member_id: Your member email address
    """
    return check_claim_status(claim_id, member_id)


@mcp.tool()
def search_providers_tool(specialty: str, location: str) -> dict:
    """
    Search for in-network healthcare providers by specialty and location.

    Args:
        specialty: Medical specialty (e.g. Cardiology, Pediatrics, Primary Care)
        location:  City and state (e.g. Austin TX, Cedar Park TX)
    """
    return search_providers(specialty, location)


@mcp.tool()
def check_coverage_tool(service_type: str) -> dict:
    """
    Check if a healthcare service is covered and what cost-sharing applies.

    Args:
        service_type: Type of service (e.g. physical therapy, emergency, dental, pharmacy)
    """
    return check_coverage(service_type)


if __name__ == "__main__":
    mcp.run()
