from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles


import os 
from dotenv import load_dotenv 
print (os.getenv("ENV"))
load_dotenv(dotenv_path=".env.production" if os.getenv("ENV") == "production" else ".env.development")

load_dotenv()


# COnfiguración de APP 
BACKEND_URL = os.getenv("BACKEND_URL")
FRONTEND_URL = os.getenv("FRONTEND_URL")
ORIGINS = '*'##os.getenv("APP_HOST").split(" ")

STATIC_FILES = "static/"
PRIVATE_FILES = "private_media/"
WPS_HOST=os.getenv ("WPS_HOTS")


JWT_SECRET_KEY :str= os.getenv ("JWT_SECRET")
JWT_EXPIRE : int = 7200
JWT_EXPIRE_RENEW_BEFORE_EXPIRE : int = 3600
TIME_ZONE = "america/guayaquil"
ALLOW_CREDENTIALS = True 
ALLOW_METHODS = ["*"]  
ALLOW_HEADERS =["*"]    

APP = FastAPI(
        redirect_slashes=False
)

# APP.mount("/static", StaticFiles(directory="static"), name="static")