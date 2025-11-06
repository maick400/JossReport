from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi import Response

def r201(data): return JSONResponse (content= jsonable_encoder(data), status_code= 201) 

def r404(message : str = 'Recurso no encontrado.'): return JSONResponse (content= {'message' : message , 'status': 'error'}, status_code= 404)
def r401(message : str = 'No está autorizado.'): return JSONResponse (content= {'message' : message , 'status': 'error'}, status_code= 401) 
def r422(message : str = 'Error validacion error.'): return JSONResponse (content= {'message' : message , 'status': 'error'}, status_code= 422) 
def r400(message : str = 'Error al procesar los datos.'): return JSONResponse (content= {'message' : message , 'status': 'error'}, status_code= 400) 


def r500(message : str = 'Error interno, comunicar al administrador.'): return JSONResponse (content= {'message' : message, 'status':"error"}, status_code= 500) 
def r307(message : str = 'Error de autenticacion.'): return JSONResponse (content= {'message' : message, 'status':"error"}, status_code= 307) 
def r409(message : str = 'Ha ocurrido una advertencia'): return JSONResponse (content= {'message' : message, 'status':"aviso"}, status_code= 409) 

def r200(response : Response = None, jr :JSONResponse =None):
    json_res= jr
    if jr:
        for cookie in response.headers.getlist("set-cookie"):
            json_res.headers.append("set-cookie", cookie)
    return json_res