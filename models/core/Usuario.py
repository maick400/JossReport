from database.postgres import pg_db
from datetime import datetime
from typing import Optional

# from models.core.UsuarioPermisos import UsuarioPermiso
# from models.core.UsuarioTipo import UsuarioTipo


class Usuario:
    def __init__(
        self,
        usuario: str,
        # usuario_tipo: UsuarioTipo,
        email: str,
        nombres: str = " ",
        fecha_creacion: Optional[datetime] = None,
        clave: Optional[bytes] = None,
        db_clave: Optional[bytes] = None,
        apellidos: Optional[str] = None,
        recuperacion_token: Optional[str] = None,
        recuperacion_token_exp: Optional[datetime] = None,
        # permisos: list[UsuarioPermiso] = []
    ):
        self.usuario = usuario
        # self.usuario_tipo = usuario_tipo
        self.email = email
        self.nombres = nombres
        self.fecha_creacion = fecha_creacion or datetime.now()
        self.clave = clave
        self.db_clave = db_clave
        self.apellidos = apellidos
        self.recuperacion_token = recuperacion_token
        self.recuperacion_token_exp = recuperacion_token_exp
        # self.permisos = permisos
        
    @staticmethod 
    def verificar_perm (data):
        return pg_db().ejecutar_json(json_data = data ,funcion='fnc_core__verificar_permiso')
    
    @staticmethod 
    def get_usuario_graduado (data):
        return pg_db().ejecutar_json(json_data = data ,funcion='fnc_std_get_usuario')
    @staticmethod 
    def get_usuario_admin (data):
        return pg_db().ejecutar_json(json_data = data ,funcion='fnc_adm_get_usuario')
    
    @staticmethod 
    def set_token (data):
        return pg_db().ejecutar_json(json_data = data ,funcion='fnc_std_set_usuario_token')
    
    @staticmethod 
    def change_password (data):
        return pg_db().ejecutar_json(json_data = data  ,funcion='fnc_std_set_password')
