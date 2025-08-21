import os
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter

import chromadb

load_dotenv()
  
client = chromadb.CloudClient(
  api_key='ck-337hiNFHdXLAPv8adctLRcnxvx2BWhum1VYHZUKSt3Fp',
  tenant='d89eb80f-89db-44c7-8cd0-a35cab9f0448',
  database='farmbuddy'
)

# TODO: fix end point for adding new docus etc
# enter which file to add
file_path = ""

if file_path.endswith(".txt"):
    loader = TextLoader(file_path)
elif file_path.endswith(".pdf"):
    loader = PyPDFLoader(file_path)
else:
    raise ValueError("Unsupported file type")

documents = loader.load()

embeddings = OpenAIEmbeddings()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 200,
)

vectorstore = Chroma(
    client=client,
    collection_name="file_embeddings",
    embedding_function=embeddings,
)

split_docs = text_splitter.split_documents(documents)

vectorstore.add_documents(split_docs)


# TO QUERY
# query = "What is this document about?"
# results = vectorstore.similarity_search(query, k=3)

# for res in results:
#     print(res.page_content[:200])
