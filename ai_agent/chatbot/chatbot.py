from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser
from langchain.schema.runnable import RunnableParallel
from vectordb.db_init import search_general, search_journal_data, add_chat_message, get_chat_context

from chatbot_ai_prompts import system_chatbot_grader, user_chatbot_template, user_grader_template, system_chatbot_template, system_chatbot_return_prompt


load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

# ------------------------------------------

# chatbot prompt assembler

# TODO: how to use in API or stream
# possibility add to buffer (previous chats)
conversation_buffer = []
def add_to_buffer(user, role, content, max_len=6):
    turn = 1
    if len(conversation_buffer) != 0:
        turn = conversation_buffer[-1]['turn']
    conversation_buffer.append({"role": role, "content": content, "turn": turn})
    if len(conversation_buffer) > max_len:
        chat_to_add = conversation_buffer.pop(0)
        add_chat_message(user, chat_to_add["role"], chat_to_add["content"], chat_to_add["turn"])

def get_convo_from_buffer():
    return "\n".join(f"{doc['role']}: {doc['content']}" for doc in conversation_buffer)


# -------------------------------------------------------------------------

# get user input
query = ...

#TODO
user = ...

# get relevant data (journal, chat, general info)
journal = search_journal_data(query, user)
chat = get_chat_context(query, user)
knowledge = search_general(query)

## Chatbot
# assemble input (current question, retrieved data)
chat_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_chatbot_template),
        ("sytem", f"last 6 interaction are:\n{get_convo_from_buffer()}")
        ("user", user_chatbot_template)
    ]
)
# send to model
chatbot_branch_chain = chat_prompt | model | StrOutputParser()


## credit scorer
# assemble input (prev score, journal entries, chat history, current user input)
# TODO: get prevous_score
prev_score = ...

scorer_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", f"{system_chatbot_grader} {system_chatbot_return_prompt}"),
        ("user", user_grader_template)
    ]
)
# send to model (output json {new_score, reason})
class CreditScoreResult(BaseModel):
    new_score: int = Field(description="Updated credit score between 0 and 100")
    reason: str = Field(description="Reason for the scoring update")

# Create parser
parser = PydanticOutputParser(pydantic_object=CreditScoreResult)

scorer_branch_chain = scorer_prompt | model.with_structured_output(CreditScoreResult)

# update db (credit score)


# merge
combined_chain = RunnableParallel(
    chatbot=chatbot_branch_chain,
    scorer=scorer_branch_chain
)

result = combined_chain.invoke({
    "prev_score": 500,
    "journal": journal,
    "chat": chat,
    "user_input": query,
    "profile": "Farmer is currently planting banana",
    "knowledge": knowledge,
})

# Chatbot
# send AI response
ai_response = result["chatbot"]
# store in buffer & store in backend db
    # TODO: if convo stopped add all messages in buffer to db 
add_to_buffer(user, "user", query)
add_to_buffer(user, "AI", ai_response)  # TODO: fix "AI" (kung ano tama)

# store in backend db
    # TODO

# Credit Scorer
# send new score/update db (score, reason)
    # TODO: check if tama
new_credit_score = result["scorer"]["new_score"]
reason = result["scorer"]["reason"]