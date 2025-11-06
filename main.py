
from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from settings import *
from fastapi.staticfiles import StaticFiles
from routes import CoreRouter


app = APP
app.mount("/static", StaticFiles(directory="static"), name="static") 
app.add_middleware(CORSMiddleware, allow_origins=ORIGINS, allow_credentials=ALLOW_CREDENTIALS,allow_methods=ALLOW_METHODS, allow_headers=ALLOW_HEADERS)
app.include_router(CoreRouter.router)