from dotenv import load_dotenv, find_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser
from langchain.schema.runnable import RunnableParallel
from ..vectordb.db_init import (search_general, search_journal_data, add_chat_message, get_chat_context, get_last_n_interactions)

from ai_agent.chatbot.chatbot_ai_prompts import (system_chatbot_grader, user_chatbot_template, user_grader_template, system_chatbot_template, system_chatbot_return_prompt)


load_dotenv(find_dotenv())

model = ChatOpenAI(model="gpt-4o-mini")

# -------------------------------------------------------------------------

## credit scorer
# assemble input (prev score, journal entries, chat history, current user input)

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


def run_chatbot(query, user, prev_score):
    # get relevant data (journal, chat, general info)
    journal = search_journal_data(query, user)
    chat = get_chat_context(query, user)
    knowledge = search_general(query)
    prev_chat, curr_turn = get_last_n_interactions(6, user)

    print("journal", journal)
    print("chat", chat)
    print("knowledge", knowledge)
    print("prev_chat", prev_chat)

    print("-----------------------------------------")

    # send to model

    ## Chatbot
    # assemble input (current question, retrieved data)
    chat_prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_chatbot_template),
            ("system", f"last 6 interaction are:\n{prev_chat}"),
            ("user", user_chatbot_template)
        ]
    )

    chatbot_branch_chain = chat_prompt | model | StrOutputParser()

    # merge
    combined_chain = RunnableParallel(
        chatbot=chatbot_branch_chain,
        scorer=scorer_branch_chain
    )

    result = combined_chain.invoke({
        "prev_score": prev_score,
        "journal": journal,
        "chat": chat,
        "user_input": query,
        "knowledge": knowledge,
    })

    # Chatbot
    # send AI response
    ai_response = result["chatbot"]

    # store in vector db
    add_chat_message(user, "user", query, curr_turn+1)
    add_chat_message(user, "AI", ai_response, curr_turn+2)

    # Credit Scorer
    # send new score/update db (score, reason)
        # TODO: check if tama
    new_credit_score = result["scorer"].new_score
    reason = result["scorer"].reason

    ret_val = {
        "response": ai_response,
        "new_credit_score": new_credit_score,
        "reason": reason
    }

    return ret_val


print(run_chatbot("How about planting bananas?", "justin", 500))