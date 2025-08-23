from langchain_community.document_loaders import TextLoader, PyPDFLoader
from dotenv import load_dotenv, find_dotenv
from langchain.text_splitter import RecursiveCharacterTextSplitter
from ai_agent.vectordb.db_init import general_vectorstore

load_dotenv(find_dotenv())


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

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 200,
)

split_docs = text_splitter.split_documents(documents)

general_vectorstore.add_documents(split_docs)