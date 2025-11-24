from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

class DBConnection:
    def __init__(self, uri: str, db_name: str):
        self.client = None
        self.db = None
        try:
            self.client = MongoClient(uri, serverSelectionTimeoutMS=5000, authSource='admin')
            self.client.admin.command('ping')
            self.db = self.client[db_name]
            print("Conexão com o MongoDB estabelecida com sucesso.")
        except ConnectionFailure as e:
            print(f"Erro ao conectar ao MongoDB: {e}")
            raise

    def get_collection(self, collection_name: str):
        return self.db[collection_name]
