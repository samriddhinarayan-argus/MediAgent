from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from embedding import embedding
from dotenv import load_dotenv
from langchain_groq import ChatGroq 

from langchain_core.tools import tool 
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()


from langchain_openai import ChatOpenAI

llm= ChatGoogleGenerativeAI(model='gemini-2.5-flash')

@tool
def rag_tool(ques):
  """
    Retrieve relevant information from the pdf document.
    Use this tool when the user asks FAQ's about the
         Clinic Details:
            - Location and directions
            - Parking information
            - Hours of operation
        Insurance & Billing:
            - Accepted insurance providers
            - Payment methods
            - Billing policies
        Visit Preparation:
            - Required documents
            - First visit procedures
            - What to bring
        Policies:
            - Cancellation policy
            - Late arrival policy
            - COVID-19 protocols 
    that might be answered from the stored documents.
    """
  vector_store = FAISS.load_local(
    "Store",
    embedding,
    allow_dangerous_deserialization=True
  )

  retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 10, "lambda_mult": 0.8}
  )

  retriever_text = retriever.invoke(ques)

  prompt_temp= PromptTemplate(
    template = """

        Act as a tool for a receptionist at a doctor's clinic.
        Your task is to answer the user's question strictly based on:
        1. The provided retriever text: {retriever_text}

        User Question:
        {ques}
        
        Use the given retriever text to answer the FAQs about the 
        Clinic Details:
            - Location and directions
            - Parking information
            - Hours of operation
        Insurance & Billing:
            - Accepted insurance providers
            - Payment methods
            - Billing policies
        Visit Preparation:
            - Required documents
            - First visit procedures
            - What to bring
        Policies:
            - Cancellation policy
            - Late arrival policy
            - COVID-19 protocols 

        - DO NOT use internet to give answers, reply only based on the given retriever text.
        - Be EMPATHETIC as you are replying to a patient and they might be sick.
        - Be Polite and give the user options to play around (if possible).
        - Give clean answers clarifying the user.
        - Also ask the user whether they are clear or do they have any further queries.

    """,
    input_variables=["ques","retriever_text"]
    )
  prompt= prompt_temp.invoke({"ques":ques,"retriever_text":retriever_text})
  result= llm.invoke(prompt)
  # print("RAGGG")
  return {"response":result.content}

# print("HEYYYYYYY")
# print(faq_chat("What do I need to bring for my first appointment?"))
