from pymongo import MongoClient 
import os


class MongoDB:
    def __init__(self, collection : str):
        self.client = MongoClient(os.getenv("MONGO_URL") or "mongodb://localhost:27017")
        self.db = self.client[ os.getenv("MONGO_DB") or "SSG"]
        self.collection = self.db[collection]
        
    def list(self,filter: dict = None) -> list[dict]:
        
        if filter :
            result = self.collection.find(filter)
        else:
            result = self.collection.find()
        data = result.to_list()
        self.client.close()
        return data
    
    def get(self, filter: dict) -> dict:
        result = self.collection.find_one(filter)
        self.client.close()
        return result
    
    def insert(self, data : any):
        if isinstance(data , dict):
            self.collection.insert_one(data)
            print("INSERT EXISTO")
        if isinstance(data , list):
            self.collection.insert_many(data)
            print("insert exitos")
        self.client.close()
        
    async def insert_or_update(self, data : dict, filter: dict):
        try:
            res = self.collection.find(filter).to_list()   
            print(res)     
            if len(res) == 0:
                self.collection.insert_one(data) 
                print("ins")
            else:
                self.collection.update_one(filter, {"$set": data})
                print("act")
        except Exception as error:
            print("assacasas asasd asd a s", error)
                
        self.client.close()
        
    def update(self, filter: dict , data: dict):
        self.collection.update_one(filter, {"$set": data})
        print("Editados con exito")
        self.client.close()
    
    
        
