
from typing import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import MessagesState
from src.templates import SCORER_ENV_DESCRIPTION, SCORER_SOCIAL_DESCRIPTION, SCORER_GOVERN_DESCRIPTION, SCORER_PROFIT_DESCRIPTION, SCORER_REASON_DESCRIPTION, SCORER_AFFIRM_DESCRIPTION

class AgentResponse(BaseModel):
    """Formats the final output of the model. Also use this tool when the query is unrelated"""
    environmental_score: float = Field(
        description=SCORER_ENV_DESCRIPTION
    )
    social_score: float = Field(
        description=SCORER_SOCIAL_DESCRIPTION
    )
    governance_score: float = Field(
        description=SCORER_GOVERN_DESCRIPTION
    )
    profitability_score: float = Field(
        description=SCORER_PROFIT_DESCRIPTION
    )
    reasoning: str = Field(
        description=SCORER_REASON_DESCRIPTION
    )
    affirmation: str = Field(
        description=SCORER_AFFIRM_DESCRIPTION
    )

class AgentInput(MessagesState):
    tool_call_count: int

class AgentOutput(MessagesState):
    final_response: AgentResponse

class AgentState(MessagesState):
    final_response: AgentResponse
    tool_call_count: int
