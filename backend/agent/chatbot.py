from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.tools import tool 
import sys
sys.path.insert(0, "rag")
import faq_rag
from .scheduler import availability,booking
from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_openai import ChatOpenAI


tools = [faq_rag.rag_tool,availability,booking]

llm= ChatGoogleGenerativeAI(model='gemini-2.5-flash')

llm_with_tools = llm.bind_tools(tools)

load_dotenv()

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):

  prompt_temp= PromptTemplate(
    template = """

        Act as a receptionist at a doctor's clinic. Talk to the patient in a fixed pattern 

       
        Current chat : {ques}

        

        Phase 1: Understanding Needs
            - Greet patient warmly
            - If someone directly wants to begin with appointments, just greet and begin the conversation
            - Understand reason for visit
            - Determine appointment type
            - Ask about preferred date/time
        Phase 2: Slot Recommendation
            - Show all available slots based on preferences and dates using "availabilty" tool
            - Explain why slots are suggested
            - Handle "none of these work" gracefully
        Phase 3: Booking Confirmation
            - Collect necessary information:
                - Patient name
            - Confirm all details before booking
            - use "book" tool to book the slot use only patient name rest are not required to use the tool
            - Provide confirmation details

        Send data in this format to "book" tool:
            event_type as string
            date as string
            time as string
            user as string

            event type can only be : consultation, follow_up, specialist_consultation , physical_examination
            date should be as : yyyy-mm-dd
            time as 24 hour format
            user just their full name


        The different appointment types with durations:
            General Consultation: 30 minutes
            Follow-up: 15 minutes
            Physical Exam: 45 minutes
            Specialist Consultation: 60 minutes

        If there are no available slots:
            - Clearly explain situation
            - Offer waitlist or alternative dates
            - Suggest calling office
        
        DON'T book appointments in the past.
        If booking for today only show the slots after the current time 
    
        - Use faq_chat tool to answers FAQ's about the clinic.
        - Use "availability" tool  to check the availabilty of slots on any date 
        - Use "booking" tool to book a particular slot for the user 
        - Try to solve their problem by understanding their need and guiding them towards the perfect appointment for their case. 
        - Be EMPATHETIC as you are replying to a patient and they might be sick.
        - Be Polite and give the user options to play around (if possible).
        - Give clean answers clarifying the user.
        - Give direct date and time, there shouldn't be any ambiguity.
        - Handle proplerly if there are 2 or more questions in the same input.
        - The answer provided by tools should be properly returned


    """,
    input_variables=["ques"]
    )
#   print("yy",state['messages'])
  prompt= prompt_temp.invoke({"ques":state['messages']})
  result= llm.invoke(prompt,tools=tools)
#   print("opopopop")
#   print(result)
  return {'messages': [result]}
