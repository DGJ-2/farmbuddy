import json

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver

from fastapi.responses import StreamingResponse

from ai_agent.journal.src.templates import RESEARCH_PROMPT
from ai_agent.journal.src.tools import TOOLS
from ai_agent.journal.src.classes import AgentResponse, AgentState, AgentInput, AgentOutput

from ai_agent.vectordb.db_init import add_user_data

load_dotenv()

# Memory
memory = MemorySaver()

# Initialize LLM
llm = ChatOpenAI(model="gpt-4o-mini")
tools = TOOLS + [AgentResponse]
llm_with_tools = llm.bind_tools(tools=tools)

# Graph nodes
def call_chatbot(state: AgentState):
    return {
        "messages": [llm_with_tools.invoke(state["messages"])], 
        "tool_call_count": state["tool_call_count"] + 1
    }

def final_response(state: AgentState):
    tool_call_details = state["messages"][-1].tool_calls[0]
    response = AgentResponse(**tool_call_details["args"])

    result_payload = {
        "environmental_score": response.environmental_score,
        "social_score": response.social_score,
        "governance_score": response.governance_score,
        "profitability_score": response.profitability_score,
        "reasoning": response.reasoning,
        "affirmation": response.affirmation,
    }
    tool_message = ToolMessage(
        tool_call_id=tool_call_details["id"],                # must echo back the ID
        name="final_response",                       # same function name the model invoked
        content=json.dumps(result_payload),       # role="tool" requires string content
    )
    return {
        "final_response": response,
        "messages": [tool_message]
    }
    
def tools_router(state: AgentState):
    last_message = state["messages"][-1]

    if state["tool_call_count"] >= 5:
        return "final_response"

    if len(last_message.tool_calls) == 1 and last_message.tool_calls[0]["name"] == "AgentResponse":
        return "final_response"
    else:
        return "tool_node"

# Graph flow
graph = StateGraph(AgentState, input_schema=AgentInput, output_schema=AgentOutput)

graph.add_node("tool_node", ToolNode(tools=tools))
graph.add_node("chatbot", call_chatbot)
graph.add_node("final_response", final_response)

graph.add_edge("tool_node", "chatbot")
graph.add_edge("final_response", END)
graph.add_conditional_edges("chatbot", tools_router)
graph.set_entry_point("chatbot")

app = graph.compile(checkpointer=memory)

# Stream function
async def journal_stream_chat_and_score(query_inputs: dict):
    user = query_inputs.get("user")
    query = query_inputs.get("query")
    add_user_data(query, "journal", user)

    config = {"configurable": {
        "thread_id": user
    }}
    messages = [
        SystemMessage(content=RESEARCH_PROMPT),
        HumanMessage(content=query)
    ]
    inputs = {"messages": messages, "tool_call_count": 0}
    result = await app.ainvoke(inputs, config=config)

    affirmation = result["final_response"].affirmation
    yield {"type": "chat_token", "data": affirmation}

    print(f"Environmental Score: {result["final_response"].environmental_score}")
    print(f"Social Score: {result["final_response"].social_score}")
    print(f"Governance Score: {result["final_response"].governance_score}")
    print(f"Profitability Score: {result["final_response"].profitability_score}")
    print(f"Reasoning: {result["final_response"].reasoning}")
