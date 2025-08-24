import json

from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver

from src.templates import RESEARCH_PROMPT
from src.tools import TOOLS
from src.classes import AgentResponse, AgentState, AgentInput, AgentOutput

load_dotenv()

# Memory
memory = MemorySaver()
config = {"configurable": {
    "thread_id": 1
}}

# Initialize LLM
llm = ChatOpenAI(model="gpt-4o-mini")
tools = TOOLS + [AgentResponse]
llm_with_tools = llm.bind_tools(tools=tools)

# Graph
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

graph = StateGraph(AgentState, input_schema=AgentInput, output_schema=AgentOutput)

graph.add_node("tool_node", ToolNode(tools=tools))
graph.add_node("chatbot", call_chatbot)
graph.add_node("final_response", final_response)

graph.add_edge("tool_node", "chatbot")
graph.add_edge("final_response", END)
graph.add_conditional_edges("chatbot", tools_router)
graph.set_entry_point("chatbot")

app = graph.compile(checkpointer=memory)

# Chatbot main
first_input = True
while True: 
    user_input = input("User: ")

    if user_input in ["exit", "end"]:
        break
    else: 
        if first_input:
            messages = [
                SystemMessage(content=RESEARCH_PROMPT),
                HumanMessage(content=user_input)
            ]
            first_input = False
        else:
            messages = [
                HumanMessage(content=user_input)
            ]

        result = app.invoke({
                "messages": messages,
                "tool_call_count": 0
            }, config=config
        )

        # TODO: Update ESG score using a simple program here

        print("AI: " + result["final_response"].affirmation)
        print("ESG score information: ", result["final_response"].model_dump())
