import chromadb
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

client = chromadb.CloudClient(
  api_key='ck-337hiNFHdXLAPv8adctLRcnxvx2BWhum1VYHZUKSt3Fp',
  tenant='d89eb80f-89db-44c7-8cd0-a35cab9f0448',
  database='farmbuddy'
)

embeddings = OpenAIEmbeddings()

general_vectorstore = Chroma(
    client=client,
    collection_name="general_docs",
    embedding_function=embeddings,
)

user_vectorstore = Chroma(
    client=client,
    collection_name="user_data",
    embedding_function=embeddings,
)

def search_general(query):
  result = general_vectorstore.similarity_search(query, k=4)
  return "\n".join(doc.page_content for doc in result)

def add_user_data(query, type, user):
  user_vectorstore.add_texts(
    texts=[query],
    metadatas=[{"user_id": user, "type": type}]
  )

def search_user_data(query, type, user):
  result = user_vectorstore.similarity_search(
    query,
    k=4,
    filter={"user_id": user, "type": type}
  )
  return "\n".join(doc.page_content for doc in result)

# to add to general knowledge 
# general_vectorstore.add_documents()

# to add to user_data
# user_vectorstore.add_texts(
#     texts=[list of strings],
#     metadatas=[{"user_id": user_id, "type": "journal" | "chat"}]
# )

# to search general
# general_vectorstore.similarity_search(query, k=4)

# to search user_data
# user_vectorstore.similarity_search(
#   query,
#   k=4,
#   filter={"user_id": user_id, "type": "chat" | "journal"}
# )