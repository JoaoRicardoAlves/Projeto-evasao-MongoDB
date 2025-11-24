from conexion.db_connection import DBConnection
from model.evasao import Evasao
from controller.controller_aluno import ControllerAluno
import random

class ControllerEvasao:
    def __init__(self, db_connection: DBConnection):
        self.db = db_connection
        self.ctrl_aluno = ControllerAluno(db_connection)

    def get_collection(self):
        return self.db.get_collection('evasoes')

    def _generate_unique_id(self):
        while True:
            new_id = random.randint(1, 9_999_999)
            if self.get_collection().count_documents({'id_evasao': new_id}) == 0:
                return new_id

    def get_all_evasoes(self):
        cursor = self.get_collection().find({}, {'_id': 0}).sort('data_evasao', -1)
        evasoes = []
        for doc in cursor:
            aluno = self.ctrl_aluno.get_aluno_by_id(doc.get('id_aluno'))
            evasoes.append(Evasao(id_evasao=doc.get('id_evasao'), data_evasao=str(doc.get('data_evasao')), motivo=doc.get('motivo'), ano_letivo=doc.get('ano_letivo'), aluno=aluno))
        return evasoes

    def get_evasao_by_id(self, id_evasao: int):
        doc = self.get_collection().find_one({'id_evasao': id_evasao}, {'_id': 0})
        if doc:
            aluno = self.ctrl_aluno.get_aluno_by_id(doc.get('id_aluno'))
            return Evasao(id_evasao=doc.get('id_evasao'), data_evasao=str(doc.get('data_evasao')), motivo=doc.get('motivo'), ano_letivo=doc.get('ano_letivo'), aluno=aluno)
        return None

    def inserir_evasao(self, evasao: Evasao):
        id_evasao = evasao.id_evasao or self._generate_unique_id()
        self.get_collection().insert_one({
            'id_evasao': id_evasao,
            'data_evasao': evasao.data_evasao,
            'motivo': evasao.motivo,
            'ano_letivo': evasao.ano_letivo,
            'id_aluno': evasao.aluno.id_aluno if evasao.aluno else None
        })
        print("Registro de evasão inserido com sucesso!")

    def atualizar_evasao(self, evasao: Evasao):
        self.get_collection().update_one({'id_evasao': evasao.id_evasao}, {
            '$set': {
                'data_evasao': evasao.data_evasao,
                'motivo': evasao.motivo,
                'ano_letivo': evasao.ano_letivo,
                'id_aluno': evasao.aluno.id_aluno if evasao.aluno else None
            }
        })
        print("Registro de evasão atualizado com sucesso!")

    def remover_evasao(self, id_evasao: int):
        self.get_collection().delete_one({'id_evasao': id_evasao})
        print("Registro de evasão removido com sucesso!")
