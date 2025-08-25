from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver

from src.templates import RESEARCH_PROMPT, FORMATTER_PROMPT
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
tools = TOOLS
llm_with_tools = llm.bind_tools(tools=tools)
llm_with_structured_output = llm.with_structured_output(AgentResponse)

# Graph
def call_chatbot(state: AgentState):
    return {
        "messages": [llm_with_tools.invoke(state["messages"])], 
    }

def final_response(state: AgentState):
    response = llm_with_structured_output.invoke([
        SystemMessage(content=FORMATTER_PROMPT),
        AIMessage(content=state["messages"][-1].content)
    ])
    return {
        "final_response": response
    }

def tools_router(state: AgentState):
    last_message = state["messages"][-1]

    if state["tool_call_count"] >= 5:
        return "final_response"

    if not last_message.tool_calls:
        return "final_response"
    else:
        state["tool_call_count"] = state["tool_call_count"] + 1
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
        print("AI: " + result["final_response"].affirmation)
        print("Backend information: ", result["final_response"].model_dump())
