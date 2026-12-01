import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME")
ENVIRONMENT = os.getenv("ENVIRONMENT")

print(APP_NAME)
print(ENVIRONMENT)

from fastapi import FastAPI
from database import create_table
from routes import router

app = FastAPI()

create_table()

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Welcomeeee"}