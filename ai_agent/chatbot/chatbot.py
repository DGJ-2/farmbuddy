from dotenv import load_dotenv, find_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser

from ai_agent.chatbot.chatbot_ai_prompts import (system_chatbot_grader, user_chatbot_template, user_grader_template, system_chatbot_template, system_chatbot_return_prompt)
from ai_agent.vectordb.db_init import add_chat_message


load_dotenv(find_dotenv())

# AI SETUP
model = ChatOpenAI(model="gpt-4o-mini", streaming=True)

class CreditScoreResult(BaseModel):
    new_score: int = Field(description="Updated credit score between 0 and 100")
    reason: str = Field(description="Reason for the scoring update")


parser = PydanticOutputParser(pydantic_object=CreditScoreResult)

# CHAINS

scorer_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", f"{system_chatbot_grader} {system_chatbot_return_prompt}"),
        ("user", user_grader_template)
    ]
)

scorer_branch_chain = scorer_prompt | model.with_structured_output(CreditScoreResult)

chat_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_chatbot_template),
        ("system", "last 6 interaction are:\n{prev_chat}"),
        ("user", user_chatbot_template)
    ]
)

chatbot_branch_chain = chat_prompt | model | StrOutputParser()


async def stream_chat_and_score(inputs: dict):
    if "prev_chat" not in inputs:
        raise ValueError("Missing prev_chat in inputs")
    
    user = inputs.get("user")
    query = inputs.get("query")
    curr_turn = inputs.get("curr_turn", 0)

    add_chat_message(user, "user", query, curr_turn+1)

    ai_response = ""

    async for token in chatbot_branch_chain.astream(inputs):
        ai_response += token
        yield {"type": "chat_token", "data": token}

    add_chat_message(user, "AI", ai_response, curr_turn+2)

    result = await scorer_branch_chain.ainvoke(inputs)
    yield {"type": "score", "data": dict(result)}