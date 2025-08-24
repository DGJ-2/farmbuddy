import chromadb
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv, find_dotenv
import os

load_dotenv(find_dotenv())

CHROMA_API_KEY = os.getenv("CHROMA_API_KEY")
CHROMA_TENANT = os.getenv("CHROMA_TENANT")
CHROMA_DATABASE = os.getenv("CHROMA_DATABASE")

client = chromadb.CloudClient(
  api_key=CHROMA_API_KEY,
  tenant=CHROMA_TENANT,
  database=CHROMA_DATABASE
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

def search_general(query: str):
  result = general_vectorstore.similarity_search(query, k=4)
  return "\n".join(doc.page_content for doc in result)

def add_user_data(query: str, type: str, user: str) -> None:
  user_vectorstore.add_texts(
    texts=[query],
    metadatas=[{"user_id": user, "type": type}]
  )

def search_journal_data(query: str, user: str) -> str:
  result = user_vectorstore.similarity_search(
    query,
    k=4,
    filter={
      "$and": [
        {"user_id": {"$eq": user}},
        {"type": {"$eq": "journal"}},
      ]
    }
  )
  return "\n".join(doc.page_content for doc in result)

def add_chat_message(user: str, role: str, content: str, turn: int) -> None:
  user_vectorstore.add_texts(
    texts=[content],
    metadatas=[{
      "user_id": user,
      "type": "chat",
      "role": role,
      "turn": turn
    }]
  )

def get_chat_context(query: str, user: str) -> str:
  result = user_vectorstore.similarity_search(
    query,
    k=6,
    filter={
      "$and": [
        {"user_id": {"$eq": user}},
        {"type": {"$eq": "chat"}},
      ]
    }
  )
  result = sorted(result, key=lambda x: x.metadata.get("turn", 0))
  return "\n".join(f"{doc.metadata.get('role')}: {doc.page_content}" for doc in result)

def get_last_n_interactions(n: int, user: str):
  collection = user_vectorstore._collection

  data = collection.get(
    where={
      "$and": [
        {"user_id": {"$eq": user}},
        {"type": {"$eq": "chat"}},
      ]
    },
    include=["documents", "metadatas"]
  )

  docs = list(zip(data["documents"], data["metadatas"]))
    
  docs = sorted(docs, key=lambda x: x[1].get("turn", 0))

  last_n = docs[-n:]

  convo = [
      f"{meta['role']}: {doc}"
      for doc, meta in last_n
      if meta.get("role") in ("user", "ai")
  ]
  
  # get turn from metadata of last doc
  last_turn = last_n[-1][1].get("turn", 0) if last_n else 0
  
  return "\n".join(convo), last_turn