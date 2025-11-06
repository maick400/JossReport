
from fastapi.responses import JSONResponse, RedirectResponse
from jose import jwt
from fastapi import Request
from  settings import * 
from datetime import timedelta, datetime

# import jwt


def create_token(data : list, expire : int = JWT_EXPIRE):
    data_token  = data

    expiration_time = datetime.utcnow() + timedelta(seconds=expire)
    data_token["exp"] = int(expiration_time.timestamp())
    token_jwt = jwt.encode( data_token, key= JWT_SECRET_KEY, algorithm= "HS256")
    return token_jwt

def get_token (token):
    try:
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=["HS256"], options={ "verify_exp" : True} )
        return  payload
    except:
        return None
    
def verify_token (token): 
    try: 
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=["HS256"], options={"verify_exp" : True})
        return payload 
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError: 
        return None 
    
def get_token_from_resquest_adm  (request : Request):
    # try:
        token = request.cookies.get ("access_token_adm")
        if not token:
            token  = request.headers.get("Authorization").replace("Bearer ", "")
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=["HS256"], options={"verify_exp" : True})
        return  payload
def get_token_from_resquest_grd  (request : Request):
    # try:
        token = request.cookies.get ("access_token_grd")
        if not token:
            token  = request.headers.get("Authorization").replace("Bearer ", "")
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=["HS256"], options={"verify_exp" : True})
        return  payload
def get_token_from_resquest_emp  (request : Request):
    # try:
        token = request.cookies.get ("access_token_emp")
        if not token:
            token  = request.headers.get("Authorization").replace("Bearer ", "")
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=["HS256"], options={"verify_exp" : True})
        return  payload
    # except :
    #     return None

def create_cookie  (response :  JSONResponse, key , value):
    res = response; 
    res = res.set_cookie(
        key= key, 
        value=value, 
        max_age=JWT_EXPIRE, 
        path="/",
        # domain=os.getenv ("APP_HOST"),        
        httponly= True if os.getenv("COOKIE_HTTPS") == "1" else False, 
        secure= True if os.getenv("COOKIE_SECURE") == "1" else False,
        samesite="lax"
    )
    return  res

def create_cookie_redirect  (response :  RedirectResponse, key , value):
    res = response; 
    res = res.set_cookie(
        key= key, 
        value=value, 
        max_age=JWT_EXPIRE, 
        path="/",
        # domain=os.getenv ("APP_HOST"),        
        httponly= True if os.getenv("COOKIE_HTTPS") == "1" else False, 
        secure= True if os.getenv("COOKIE_SECURE") == "1" else False,
        samesite="lax"
    )
    return  res
        
    