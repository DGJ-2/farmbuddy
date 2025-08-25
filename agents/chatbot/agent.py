
import json

from dotenv import load_dotenv, find_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import ToolMessage, SystemMessage, HumanMessage
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate

from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver

from agents.chatbot.src.templates import *
from agents.chatbot.src.tools import TOOLS
from agents.chatbot.src.classes import AgentResponse, AgentState, AgentInput, AgentOutput
from agents.vectordb.db_init import add_chat_message

load_dotenv(find_dotenv())

# LLM SETUP
llm = ChatOpenAI(model="gpt-4o-mini", streaming=True)
tools = TOOLS + [AgentResponse]
llm_with_tools = llm.bind_tools(tools=tools)

# MEMORY
memory = MemorySaver()

# CHAINS
chat_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_chatbot_template),
        ("system", "last 6 interaction are:\n{prev_chat}"),
        ("user", user_chatbot_template)
    ]
)

chatbot_branch_chain = chat_prompt | llm | StrOutputParser()

# GRAPH NODES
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
    }
    tool_message = ToolMessage(
        tool_call_id=tool_call_details["id"],               
        name="final_response",                       
        content=json.dumps(result_payload),       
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

# GRAPHS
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
async def stream_chat_and_score(inputs: dict):
    # Advising
    if "prev_chat" not in inputs:
        raise ValueError("Missing prev_chat in inputs")
    
    user = inputs.get("user")
    query = inputs.get("user_input")
    curr_turn = inputs.get("curr_turn", 0)

    add_chat_message(user, "user", query, curr_turn+1)

    ai_response = ""

    async for token in chatbot_branch_chain.astream(inputs):
        ai_response += token
        yield {"type": "chat_token", "data": token}

    add_chat_message(user, "AI", ai_response, curr_turn+2)

    # Scoring
    config = {"configurable": {
        "thread_id": user
    }}
    messages = [
        SystemMessage(content=RESEARCH_PROMPT),
        HumanMessage(content=query)
    ]
    scoring_inputs = {"messages": messages, "tool_call_count": 0}
    result = await app.ainvoke(scoring_inputs, config=config)
    
    print(f"Environmental Score: {result["final_response"].environmental_score}")
    print(f"Social Score: {result["final_response"].social_score}")
    print(f"Governance Score: {result["final_response"].governance_score}")
    print(f"Profitability Score: {result["final_response"].profitability_score}")
    print(f"Reasoning: {result["final_response"].reasoning}")