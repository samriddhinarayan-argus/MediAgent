from fastapi import APIRouter
from agent.workflow import chats

router = APIRouter(
    prefix="/chat",
    tags=['Chat']
)


@router.post("/")
def chat(input_msg: str,uuid:str):
    return chats(input_msg,uuid)
    