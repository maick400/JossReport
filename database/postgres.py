import asyncpg
import os
import json

class pg_db:
    def __init__(self):
        self.user = os.getenv("PG_USER")
        self.password = os.getenv("PG_PASSWORD")
        # self.database = os.getenv("PG_DATABASE")
        self.database = "SSG3"
        self.host = os.getenv("PG_HOST")
        self.port = os.getenv("PG_PORT")
        self.conn = None

    async def conectar(self):
        # Asegúrate de usar 'await' aquí
        self.conn = await asyncpg.connect(
            user=self.user,
            password=self.password, 
            database=self.database,
            host=self.host,
            port=self.port
        )


    async def cerrar(self):
        if self.conn:
            await self.conn.close()
            self.conn = None
            
            

    async def ejecutar_json(self, json_data : dict = None, funcion : str = "") -> dict:
        try:
            await self.conectar()
            resultado = None
            if  json_data :
                params =  json.dumps(json_data)
                resultado = await self.conn.fetchval(f"SELECT {funcion}($1::json)", params)
            else:
                resultado = await self.conn.fetchval(f"SELECT {funcion}()")
            return json.loads(resultado) if resultado else None
        except Exception as e:
            print("Error dentro de la conexion de base de datos")
            print("\n ", e)
            print("\n Fin error de base de datos ")
            return resultado or  {"content" : "Error en la base de datos", "status_code" : 400}
        finally:
            await self.cerrar()

    async def ejecutar(self, data : int = None, funcion : str = "") -> dict:
        try:
            print (f"{self.user}, {self.password}, {self.database}, {self.host}, {self.port}")
            await self.conectar()
            resultado = None
            if  data :
                resultado = await self.conn.fetchval(f"SELECT {funcion}($1)", data)
            else:
                resultado = await self.conn.fetchval(f"SELECT {funcion}()")
            return json.loads(resultado) if resultado else None
        except Exception as e:
            print("Error dentro de la conexion de base de datos")
            print("\n ", e)
            print("\n Fin error de base de datos ")
            return resultado or  {"content" : "Error en la base de datos", "status_code" : 400}
        finally:
            await self.cerrar()



    async def ejecutar_consulta(self, tabla, columna, valor):
        try:
            await self.conectar()  # Agregar 'await' aquí
            resultado = await self.conn.fetchval(f"SELECT EXISTS (SELECT * FROM {tabla} WHERE {columna}::text = $1)", valor)
            return resultado
        except Exception as e:
            print(e)
            return None
        finally:
            await self.cerrar()
