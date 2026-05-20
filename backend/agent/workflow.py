from langgraph.graph import StateGraph, START
from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, BaseMessage
from langgraph.prebuilt import ToolNode, tools_condition

from langgraph.checkpoint.sqlite import SqliteSaver 
import sqlite3
from langchain_core.tools import tool 
import sys
sys.path.insert(0, "rag")
import faq_rag
from .chatbot import chat_node
from .scheduler import availability,booking


tools = [faq_rag.rag_tool,availability,booking]




class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

tool_node = ToolNode(tools)

graph = StateGraph(ChatState)

graph.add_node('chat_node', chat_node)
graph.add_node('tools', tool_node)

graph.add_edge(START, 'chat_node')
graph.add_conditional_edges('chat_node', tools_condition)
graph.add_edge('tools', 'chat_node')


conn = sqlite3.connect(database='chatbot.db', check_same_thread=False)

checkpointer = SqliteSaver(conn=conn)

chatbot = graph.compile(checkpointer=checkpointer)

def chats(ques:str,uuid: str):
    CONFIG = {'configurable': {'thread_id': uuid}}
    response = chatbot.invoke({'messages': [HumanMessage(content=ques)]}, config=CONFIG)
    return response['messages'][-1].content



