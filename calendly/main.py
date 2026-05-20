from fastapi import FastAPI, HTTPException
from datetime import datetime, timedelta
import json
from database import SessionLocal, Booking
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:8000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["new_access_token"]
)


with open("event_types.json") as f:
    EVENT_TYPES = json.load(f)

bookings = []

@app.get("/event-types")
def get_event_types():
    return EVENT_TYPES

def generate_slots(start: str, end: str, duration: int):
    slots = []
    start_time = datetime.strptime(start, "%H:%M")
    end_time = datetime.strptime(end, "%H:%M")

    while start_time + timedelta(minutes=duration) <= end_time:
        slots.append(start_time.strftime("%H:%M"))
        start_time += timedelta(minutes=duration)

    return slots


def is_conflict(date, start_time_str, duration_minutes):
    db = SessionLocal()

    new_start = datetime.strptime(f"{date} {start_time_str}", "%Y-%m-%d %H:%M")
    new_end = new_start + timedelta(minutes=duration_minutes)

    bookings = db.query(Booking).filter(Booking.date == date).all()

    for b in bookings:
        event = EVENT_TYPES[b.event_type]
        booked_start = datetime.strptime(f"{b.date} {b.time}", "%Y-%m-%d %H:%M")
        booked_end = booked_start + timedelta(minutes=event["duration"])

        if new_start < booked_end and booked_start < new_end:
            return True

    return False


@app.get("/availability")
def check_availability(event_type: str, date: str):
    event = EVENT_TYPES[event_type]

    booking_date = datetime.strptime(date, "%Y-%m-%d").date()
    now = datetime.now()

    if booking_date < now.date():
        raise HTTPException(400, "Cannot check availability for a past date")

    slots = generate_slots(event["start"], event["end"], event["duration"])

    free_slots = []
    for s in slots:
        slot_time = datetime.strptime(s, "%H:%M").time()

        if booking_date == now.date() and slot_time <= now.time():
            continue

        if not is_conflict(date, s, event["duration"]):
            free_slots.append(s)

    if not free_slots:
        raise HTTPException(400, "No available slots found for the selected date")

    return {"slots": free_slots}

@app.post("/book")
def book(event_type: str, date: str, time: str, user: str):

    booking_date = datetime.strptime(date, "%Y-%m-%d").date()
    booking_time = datetime.strptime(time, "%H:%M").time()

    now = datetime.now()

    if booking_date < now.date():
        raise HTTPException(400, "Cannot book an appointment in the past")

    if booking_date == now.date() and booking_time <= now.time():
        raise HTTPException(400, "Cannot book an appointment in the past time slot")


    duration = EVENT_TYPES[event_type]["duration"]

    if is_conflict(date, time, duration):
        raise HTTPException(400, "Slot overlaps with an existing booking")

    db = SessionLocal()
    booking = Booking(
        event_type=event_type,
        date=date,
        time=time,
        user=user
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {
        "status": "confirmed",
        "id": booking.id,
        "event_type": event_type,
        "date": date,
        "time": time
    }
