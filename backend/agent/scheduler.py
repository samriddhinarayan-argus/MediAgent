from langchain_core.tools import tool 
import requests

@tool
def availability(event_type:str , date : str):
    """
    This is a tool used to check the availabilty of slots on any date 

    Input : 
    event_type as string
    date as string


    event type can only be : consultation, follow_up, specialist_consultation , physical_examination

    date should be as : yyyy-mm-dd


        DON'T book appointments in the past.
        If booking for today only show the slots after the current time
   
    """
    url = "http://127.0.0.1:8001/availability"
    payload = {
        'event_type' : event_type,
        'date' : date
    }
    response = requests.get(url,payload)
    # print("BBBBBB")
    # print(response)
    return response.json()


# print("AAA")

# print(availability("consultation", "2025-12-9"))





@tool
def booking(event_type:str , date : str,time: str,user:str):
# def booking():
    """
    This is a tool used to book a slot

    Input : 
    event_type as string
    date as string
    time as string
    user as string


    event type can only be : consultation, follow_up, specialist_consultation , physical_examination

    date should be as : yyyy-mm-dd


        DON'T book appointments in the past.
        If booking for today only show the slots after the current time
   
    """
    url = "http://127.0.0.1:8001/book"
    payload = {
        'event_type' : event_type,
        'date' : date,
        'time' : time,
        'user' : user
    }
    # print("p",payload)
    response = requests.post(url,params=payload)
    # print("CCCCCC")
    # print(response)
    return response.json()


# print("DDDDD")

# print(booking())
# print(res)
