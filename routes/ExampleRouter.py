from fastapi import APIRouter, Request 
from fastapi.responses import JSONResponse
# from schemas.core.UsuarioTipoSchema import UsuarioTipo
from settings import *



router = APIRouter(
    prefix="/std/graduado",
    tags=["graduado"],
 )




# @router.post("/get_graduado/me",  dependencies=[Depends(VerificarPermisosGraduado("STDMENPERF"))], response_class=JSONResponse)
# async def get_graduado (request : Request, response : Response):
#     token = get_token_from_resquest_grd (request)
#     graduado = await Graduado.get_graduado_by_user({"user": token['user']})
#     return r200(response, JSONResponse(** graduado) )
