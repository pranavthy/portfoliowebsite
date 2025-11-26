from pydantic import BaseModel

class Message_schema(BaseModel):
    person_id:str
    person_name:str
    email_id:str
    person_message:str