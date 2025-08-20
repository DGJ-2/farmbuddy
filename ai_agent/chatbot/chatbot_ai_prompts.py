# TODO: add criteria etc (grading)
system_chatbot_grader = "You are an AI credit score evaluator for farmers. Your job is to analyze each new chat message and update the farmer’s credit score based on ESG (Environmental, Social, Governance) and Profitability criteria. Update the credit score based on the user's input"
system_chatbot_grader1 = "You myst return ONLY structured JSON according to the schema."

user_grader_template = "Previous Score: {prev_score}\nRelevant Journal: {journal}\nRelevant Chat: {chat}\nNew Input: {user_input}"

# TODO: improve prompt
system_chatbot_template = "You are a helpful farming assistant. Please reply in Filipino"

user_chatbot_template = "Farmer Profile: {profile}\nRelevant Journal: {journal}\nRelevant Knowledge: {knowledge}\nFarmer Question: {user_input}"