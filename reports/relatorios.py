from conexion.db_connection import DBConnection
from bson.son import SON

class Relatorios:
    def __init__(self, db: DBConnection):
        self.db = db

    def gerar_relatorio_evasao_detalhada(self):
        """
        Gera um relatório que junta dados de evasões, alunos e escolas.
        """
        try:
            # Pipeline de agregação para juntar as coleções
            pipeline = [
                {
                    '$lookup': {
                        'from': 'alunos', 
                        'localField': 'id_aluno', 
                        'foreignField': 'id_aluno', 
                        'as': 'aluno_info'
                    }
                },
                {'$unwind': '$aluno_info'},
                {
                    '$lookup': {
                        'from': 'escolas', 
                        'localField': 'aluno_info.id_escola', 
                        'foreignField': 'id_escola', 
                        'as': 'escola_info'
                    }
                },
                {'$unwind': '$escola_info'},
                {
                    '$project': {
                        '_id': 0,
                        'Nome Aluno': '$aluno_info.nome_aluno',
                        'Data Evasão': '$data_evasao',
                        'Motivo': '$motivo',
                        'Nome Escola': '$escola_info.nome_escola',
                        'Cidade Escola': '$escola_info.cidade'
                    }
                }
            ]
            
            resultados = list(self.db.get_collection('evasoes').aggregate(pipeline))

            if not resultados:
                print("Nenhum dado encontrado para o relatório.")
                return

            print("\n-- RELATÓRIO DE EVASÃO DETALHADA --")
            for r in resultados:
                print(f"Aluno: {r['Nome Aluno']}, Escola: {r['Nome Escola']} ({r['Cidade Escola']}), Motivo: {r['Motivo']}, Data: {r['Data Evasão'].strftime('%d/%m/%Y')}")

        except Exception as e:
            print(f"Erro ao gerar relatório detalhado: {e}")

    def gerar_relatorio_evasao_por_motivo(self):
        """
        Gera um relatório que agrupa o total de evasões por motivo.
        """
        try:
            pipeline = [
                {'$group': {'_id': '$motivo', 'total': {'$sum': 1}}},
                {'$sort': SON([('total', -1)])} # Ordena do maior para o menor
            ]
            resultados = list(self.db.get_collection('evasoes').aggregate(pipeline))

            print("\n-- TOTAL DE EVASÕES POR MOTIVO --")
            for r in resultados:
                print(f"Motivo: {r['_id']}, Total: {r['total']}")
        except Exception as e:
            print(f"Erro ao gerar relatório por motivo: {e}")