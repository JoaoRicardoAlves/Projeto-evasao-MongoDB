from conexion.db_connection import DBConnection

class SplashScreen:
    def __init__(self, db: DBConnection):
        self.db = db

    def get_counts(self):
        """Obtém a contagem de documentos de cada coleção principal."""
        try:
            # Acessa as coleções e conta os documentos
            escolas_count = self.db.get_collection('escolas').count_documents({})
            alunos_count = self.db.get_collection('alunos').count_documents({})
            evasoes_count = self.db.get_collection('evasoes').count_documents({})
            
            counts = {
                "escolas": escolas_count,
                "alunos": alunos_count,
                "evasoes": evasoes_count
            }
            return counts
        except Exception as e:
            print(f"Erro ao obter contagem de registros no MongoDB: {e}")
            return {"escolas": 0, "alunos": 0, "evasoes": 0}

    def display(self):
        """Exibe a tela de boas-vindas com as contagens."""
        counts = self.get_counts()
        print("############################################################")
        print("##                                                        ##")
        print("##      SISTEMA DE ANÁLISE DE EVASÃO ESCOLAR              ##")
        print("##                                                        ##")
        print("############################################################")
        print("\nTOTAL DE REGISTROS EXISTENTES:")
        print(f"1 - ESCOLAS: {counts['escolas']}")
        print(f"2 - ALUNOS: {counts['alunos']}")
        print(f"3 - EVASÕES: {counts['evasoes']}")
        print("\nCRIADO POR:")
        print("- JOAO RICARDO, KEVEN PEREIRA, MATHEUS CARVALHO, DAVI MARTILIO, FERNANDO BICALHO")
        print("\nDISCIPLINA: Banco de Dados")
        print("2025/2")
        print("PROFESSOR: Howard Roatti")
        print("############################################################\n")