from database.postgres import pg_db 
from database.mongo import MongoDB
from tools.cookies import create_cookie, create_token, get_token
from tools.responses import r401
from fastapi import Cookie, HTTPException, Request, Response
from fastapi.responses import JSONResponse
from models.core.Usuario import Usuario
from settings import  JWT_EXPIRE, JWT_EXPIRE_RENEW_BEFORE_EXPIRE
from datetime import datetime
from typing import Literal
import random
import string
import time
import os

class VerificarPermisosAdmin: 
    def __init__(self, permiso : str ):
        self.permiso = permiso
        
        
    def __call__(self, access_token_adm: str = Cookie(None), request : Request = None, response : Response =None):
        # Obtener rol para firebase 
        
        
        # Bandera para saber si es cookie o bearer  
        is_cookie = True
        
        # Si no hay token en la cookie, entonces se obtiene del header
        if not access_token_adm :
        # Obtienes el autorization del header del en caso de ser por bearer
            auth_header = request.headers.get("Authorization") 
            print("autenticacion con bearer")
            is_cookie = False
            
            # Si no hay token en el header, entonces se lanza una excepcion
            if not auth_header or not auth_header.startswith("Bearer "):
                raise HTTPException(401, "Acceso no autorizado.")
            else:
                print("Bearer")
                # Se quita el prefijo Bearer del token
                access_token_adm = auth_header.replace("Bearer ", "")
            
        # Obtener token de la cookie 
        token = get_token( access_token_adm)
        # obtener usuario  
        
        if token is None:
            print("token invalido")
            raise HTTPException(401, "token invalido.")
        
        user_id = token["user"]
        user_auth  =  MongoDB("users.admins").get({"usuario" : user_id })

        # recuperar datos de firebase
        # print(user_data)
        

        # si no es el token igual al de firebase 
        if (access_token_adm != user_auth["token"]):
            print("ELiminacion de token")
            response.delete_cookie("access_token_adm")
            raise HTTPException(401, "token invalido.")
        
        
        # Dos tiempos en UTC
        diff = token["exp"] - int(datetime.utcnow().timestamp()) 
        
        
               # Validación de expiración
               # Validación de expiración
        now = int(datetime.utcnow().timestamp())
        diff = token.get("exp", 0) - now
        if diff <= 0:
            response.delete_cookie("access_token_adm")
            raise HTTPException(401, "El token ha expirado.")

        # Renovación automática si es cookie y está por expirar
        if is_cookie and diff < JWT_EXPIRE_RENEW_BEFORE_EXPIRE and not user_auth["refresh_token_flag"]:
            nuevo_token = create_token(token)
            response.set_cookie("access_token_adm", nuevo_token,                           
            max_age=JWT_EXPIRE, 
            path="/",
            # domain=os.getenv ("APP_HOST"),        
            httponly= True if os.getenv("COOKIE_HTTPS") == "1" else False, 
            secure= True if os.getenv("COOKIE_SECURE") == "1" else False,
            samesite="lax"
            )
            # response  = create_cookie( response= response, key="access_token_adm", value= nuevo_token )
            MongoDB("users.admins").update({"usuario" : user_id }, {"refresh_token_flag": True, "token": nuevo_token, "refresh_token_flag": False})




        if self.permiso not in  user_auth["permisos"]:
            raise HTTPException(403, "Permiso denegado.")

    
 