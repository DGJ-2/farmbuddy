from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser
from langchain.schema.runnable import RunnableParallel
from vectordb.db_init import search_general, search_user_data

from chatbot_ai_prompts import system_chatbot_grader, user_chatbot_template, user_grader_template, system_chatbot_template, system_chatbot_grader1


load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

db = ...    # what database to use



# def get_relevant_data(query):
#     # TODO: update based on db to use for embedding
#     embedding_retriever = db.as_retriever(
#         search_type="similarity_score_threshold",
#         search_kwargs={"k": 10, "score_threshold": 0.9}
#     )

#     return embedding_retriever.invoke(query)


# scorer chain
    # get relevant data (prev score, data from journal&chat)
    # assemble input (prev score, journal entries, chat history, current user input)
    # send to model (output json {new_score, reason})
    # update db (credit score)

scorer_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", f"{system_chatbot_grader} {system_chatbot_grader1}"),
        ("user", user_grader_template)
    ]
)

# Define schema
class CreditScoreResult(BaseModel):
    new_score: int = Field(description="Updated credit score between 0 and 100")
    reason: str = Field(description="Reason for the scoring update")

# Create parser
parser = PydanticOutputParser(pydantic_object=CreditScoreResult)

scorer_branch_chain = scorer_prompt | model.with_structured_output(CreditScoreResult)

# chatbot chain
    # get relevant data (user data & documents)
    # assemble input (current question, retrieved data)
    # send to model
    # update db (chat)
    # return answer

chat_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_chatbot_template),
        ("user", user_chatbot_template)
    ]
)

chatbot_branch_chain = chat_prompt | model | StrOutputParser()

# main
# TODO: put in a loop

# get user input
query = ...

# get relevant embeddings from db
journal = search_user_data(query, "journal", user)
chat = search_user_data(query, "chat", user)
knowledge = search_general(query)

## SPLIT
    # Input to ESG Scoring Model

    # Update ESG Score


    # Input to chatbot model


    # store chat convo in db

combined_chain = RunnableParallel(
    chatbot=chatbot_branch_chain,
    scorer=scorer_branch_chain
)

# TODO
# database
# how to get chat and journal data
# how to get docs data
# create the user input
# how to update db (chat, credit score)

result = combined_chain.invoke({
    "prev_score": 500,
    "journal": journal,
    "chat": chat,
    "user_input": query,
    "profile": "Farmer is currently planting banana",
    "knowledge": knowledge,
})

print("AI Response:", result["chatbot"])
print()
print("Score:", result["scorer"].new_score, "-", result["scorer"].reason)