from pydantic import BaseModel


class AgentQuery(BaseModel):
    query: str      # What the member wants to know


class AgentResponse(BaseModel):
    answer: str             # Claude's final plain-English answer
    tools_called: list[str] # Names of tools Claude called (for transparency)
