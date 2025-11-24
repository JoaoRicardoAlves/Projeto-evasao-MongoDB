from conexion.db_connection import DBConnection
from model.escola import Escola
import random

class ControllerEscola:
    def __init__(self, db_connection: DBConnection):
        self.db = db_connection

    def get_collection(self):
        return self.db.get_collection('escolas')

    def _generate_unique_id(self):
        while True:
            new_id = random.randint(1, 9_999_999)
            if self.get_collection().count_documents({'id_escola': new_id}) == 0:
                return new_id

    def get_escola_by_id(self, id_escola: int):
        doc = self.get_collection().find_one({'id_escola': id_escola}, {'_id': 0})
        if doc:
            return Escola(id_escola=doc.get('id_escola'), nome_escola=doc.get('nome_escola'), cidade=doc.get('cidade'), estado=doc.get('estado'), regiao=doc.get('regiao'))
        return None

    def get_all_escolas(self):
        cursor = self.get_collection().find({}, {'_id': 0, 'id_escola': 1, 'nome_escola': 1, 'cidade': 1, 'estado': 1}).sort('nome_escola', 1)
        escolas = []
        for doc in cursor:
            escolas.append(Escola(id_escola=doc.get('id_escola'), nome_escola=doc.get('nome_escola'), cidade=doc.get('cidade'), estado=doc.get('estado')))
        return escolas

    def inserir_escola(self, escola: Escola):
        id_escola = escola.id_escola or self._generate_unique_id()
        self.get_collection().insert_one({
            'id_escola': id_escola,
            'nome_escola': escola.nome_escola,
            'cidade': escola.cidade,
            'estado': escola.estado,
            'regiao': escola.regiao
        })
        print("Escola inserida com sucesso!")

    def atualizar_escola(self, escola: Escola):
        self.get_collection().update_one({'id_escola': escola.id_escola}, {
            '$set': {
                'nome_escola': escola.nome_escola,
                'cidade': escola.cidade,
                'estado': escola.estado,
                'regiao': escola.regiao
            }
        })
        print("Escola atualizada com sucesso!")

    def remover_escola(self, id_escola: int):
        alunos_col = self.db.get_collection('alunos')
        if alunos_col.count_documents({'id_escola': id_escola}) > 0:
            print(f"Erro: A escola com ID {id_escola} não pode ser removida pois está associada a alunos.")
            return
        self.get_collection().delete_one({'id_escola': id_escola})
        print("Escola removida com sucesso!")
