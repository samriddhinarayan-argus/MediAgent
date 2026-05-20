# pip install langchain langchain-community langchain-text-splitters pypdf langchain_google_genai transformers faiss-cpu
# pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
from embedding import embedding


load_dotenv()

loader = PyPDFLoader("docs/Clinic_Information.pdf")

docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=50,
)

chunks=splitter.split_documents(docs)
# print(len(chunks))

vector_store = FAISS.from_documents(
    documents=chunks,
    embedding=embedding
)

vector_store.save_local("Store")

