from sqlalchemy import Column,Integer,String,select
from database import Base

class Message(Base):
    __tablename__ = 'Messages'

    person_id = Column(Integer , primary_key=True , index=True , autoincrement=True)
    person_name = Column(String(100) ,index=True)
    email_id = Column(String(200) , unique=True)
    person_message = Column(String(2000))