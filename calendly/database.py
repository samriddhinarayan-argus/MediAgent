from sqlalchemy import Column, Integer, String, Date, Time
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

Base = declarative_base()

engine = create_engine("sqlite:///appointments.db", 
        connect_args={"check_same_thread": False},pool_size=20,      
    max_overflow=30,   
    pool_timeout=60,   
    pool_recycle=3600  )
SessionLocal = sessionmaker(bind=engine, autoflush=False)

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    event_type = Column(String, index=True)
    date = Column(String, index=True)   
    time = Column(String)               
    user = Column(String)

Base.metadata.create_all(bind=engine)
