from fastapi import FastAPI,HTTPException,Depends,status,Request,Form
from fastapi.responses import HTMLResponse
from typing import Annotated
from database import engine,sessionlocal
from sqlalchemy.orm import Session 
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import models
from models import Message
from schemas import Message_schema

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session,Depends(get_db)]

templates = Jinja2Templates(directory = "templates")
app.mount("/static",StaticFiles(directory="static"),name="static")

@app.get("/",response_class=HTMLResponse)
async def get_home_page(request: Request):
    return templates.TemplateResponse("home_page.html",{"request": request})

@app.get("/about",response_class=HTMLResponse)
async def get_about_page(request: Request):
    return templates.TemplateResponse("about_page.html",{"request": request})

@app.get("/skills",response_class=HTMLResponse)
async def get_about_skills(request: Request):
    return templates.TemplateResponse("skills.html",{"request": request})

@app.get("/experience",response_class=HTMLResponse)
async def get_about_experience(request: Request):
    return templates.TemplateResponse("experience.html",{"request": request})

@app.get("/education",response_class=HTMLResponse)
async def get_about_education(request: Request):
    return templates.TemplateResponse("education.html",{"request": request})

@app.get("/services",response_class=HTMLResponse)
async def get_services_page(request: Request):
    return templates.TemplateResponse("services_page.html",{"request": request})

@app.get("/work",response_class=HTMLResponse)
async def get_work_page(request: Request):
    return templates.TemplateResponse("works_page.html",{"request": request})

@app.get("/contact",response_class=HTMLResponse)
async def get_store_message(request: Request):
    return templates.TemplateResponse("contact_page.html",{"request": request})


@app.post("/contact",status_code=status.HTTP_201_CREATED)
async def store_message(db:db_dependency,person_name:str=Form(...),email_id:str=Form(...),person_message:str=Form(...)):
    db_person=models.Message(person_name=person_name,email_id=email_id,person_message=person_message)
    db.add(db_person)
    db.commit()
    db.refresh(db_person)