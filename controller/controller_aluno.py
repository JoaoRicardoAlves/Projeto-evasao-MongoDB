from conexion.db_connection import DBConnection
from model.aluno import Aluno
from controller.controller_escola import ControllerEscola
from model.escola import Escola
import random

class ControllerAluno:
    def __init__(self, db_connection: DBConnection):
        self.db = db_connection
        self.ctrl_escola = ControllerEscola(db_connection)

    def get_collection(self):
        return self.db.get_collection('alunos')

    def _generate_unique_id(self):
        while True:
            new_id = random.randint(1, 9_999_999)
            if self.get_collection().count_documents({'id_aluno': new_id}) == 0:
                return new_id

    def get_aluno_by_id(self, id_aluno: int):
        doc = self.get_collection().find_one({'id_aluno': id_aluno}, {'_id': 0})
        if doc:
            escola = self.ctrl_escola.get_escola_by_id(doc.get('id_escola'))
            return Aluno(id_aluno=doc.get('id_aluno'), nome_aluno=doc.get('nome_aluno'), data_nascimento=str(doc.get('data_nascimento')), escola=escola)
        return None

    def get_all_alunos(self):
        cursor = self.get_collection().find({}, {'_id': 0, 'id_aluno': 1, 'nome_aluno': 1, 'id_escola': 1}).sort('nome_aluno', 1)
        alunos = []
        for doc in cursor:
            alunos.append(Aluno(id_aluno=doc.get('id_aluno'), nome_aluno=doc.get('nome_aluno'), escola=Escola(id_escola=doc.get('id_escola'))))
        return alunos

    def inserir_aluno(self, aluno: Aluno):
        id_aluno = aluno.id_aluno or self._generate_unique_id()
        self.get_collection().insert_one({
            'id_aluno': id_aluno,
            'nome_aluno': aluno.nome_aluno,
            'data_nascimento': aluno.data_nascimento,
            'id_escola': aluno.escola.id_escola if aluno.escola else None
        })
        print("Aluno inserido com sucesso!")

    def atualizar_aluno(self, aluno: Aluno):
        self.get_collection().update_one({'id_aluno': aluno.id_aluno}, {
            '$set': {
                'nome_aluno': aluno.nome_aluno,
                'data_nascimento': aluno.data_nascimento,
                'id_escola': aluno.escola.id_escola if aluno.escola else None
            }
        })
        print("Aluno atualizado com sucesso!")

    def remover_aluno(self, id_aluno: int):
        evasoes_col = self.db.get_collection('evasoes')
        if evasoes_col.count_documents({'id_aluno': id_aluno}) > 0:
            print(f"Erro: O aluno com ID {id_aluno} não pode ser removido pois possui um registro de evasão.")
            return
        self.get_collection().delete_one({'id_aluno': id_aluno})
        print("Aluno removido com sucesso!")
