
from pydantic import BaseModel, Field
from langgraph.graph import MessagesState
from agents.chatbot.src.templates import *

class AgentResponse(BaseModel):
    """Formats the final output of the model. Also use this tool when the query is unrelated"""
    environmental_score: float = Field(
        description=INTERACTION_ENV_DESCRIPTION
    )
    social_score: float = Field(
        description=INTERACTION_SOCIAL_DESCRIPTION
    )
    governance_score: float = Field(
        description=INTERACTION_GOVERN_DESCRIPTION
    )
    profitability_score: float = Field(
        description=INTERACTION_PROFIT_DESCRIPTION
    )
    reasoning: str = Field(
        description=INTERACTION_REASON_DESCRIPTION
    )

class AgentInput(MessagesState):
    tool_call_count: int

class AgentOutput(MessagesState):
    final_response: AgentResponse

class AgentState(MessagesState):
    final_response: AgentResponse
    tool_call_count: int
