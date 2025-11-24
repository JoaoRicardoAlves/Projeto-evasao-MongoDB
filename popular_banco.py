from faker import Faker
import random
from datetime import datetime, time

# ====================================================================
# CONFIGURAÇÕES
# ====================================================================
NUM_ESCOLAS = 50
NUM_ALUNOS = 2000
PERCENTUAL_EVASAO = 0.15  # 15%

faker = Faker("pt_BR")


# ====================================================================
# 1) POPULAR ESCOLAS
# ====================================================================
def popular_escolas(db_conn):
    col_escolas = db_conn.get_collection("escolas")
    print(f"Inserindo {NUM_ESCOLAS} escolas...")

    regioes = ["Sudeste", "Sul", "Nordeste", "Norte", "Centro-Oeste"]
    escolas_docs = []

    for _ in range(NUM_ESCOLAS):
        escolas_docs.append({
            "id_escola": faker.random_int(min=1, max=9999999),
            "nome_escola": f"Escola Estadual {faker.last_name()} {faker.last_name()}",
            "cidade": faker.city(),
            "estado": faker.state_abbr(),
            "regiao": random.choice(regioes)
        })

    col_escolas.insert_many(escolas_docs)
    print("✔ Escolas inseridas.")


# ====================================================================
# 2) POPULAR ALUNOS
# ====================================================================
def popular_alunos(db_conn):
    col_escolas = db_conn.get_collection("escolas")
    col_alunos = db_conn.get_collection("alunos")
    print(f"Inserindo {NUM_ALUNOS} alunos...")

    escolas = list(col_escolas.find({}, {"_id": 0, "id_escola": 1}))
    escola_ids = [e["id_escola"] for e in escolas]

    alunos_docs = []

    for _ in range(NUM_ALUNOS):
        dob = faker.date_of_birth(minimum_age=15, maximum_age=18)
        dob_dt = datetime.combine(dob, time.min)
        alunos_docs.append({
            "id_aluno": faker.random_int(min=1, max=9999999),
            "nome_aluno": faker.name(),
            "data_nascimento": dob_dt,
            "id_escola": random.choice(escola_ids)
        })

    col_alunos.insert_many(alunos_docs)
    print("✔ Alunos inseridos.")


# ====================================================================
# 3) POPULAR EVASÕES
# ====================================================================
def popular_evasoes(db_conn):
    col_alunos = db_conn.get_collection("alunos")
    col_evasoes = db_conn.get_collection("evasoes")
    print(f"Gerando evasões...")

    motivos = [
        "Necessidade de trabalhar",
        "Falta de interesse nos estudos",
        "Dificuldades de aprendizado",
        "Problemas familiares",
        "Mudança de cidade/estado",
        "Gravidez na adolescência",
        "Bullying"
    ]

    alunos = list(col_alunos.find({}, {"_id": 0, "id_aluno": 1}))
    aluno_ids = [a["id_aluno"] for a in alunos]

    num_evasoes = int(len(aluno_ids) * PERCENTUAL_EVASAO)
    selecionados = random.sample(aluno_ids, num_evasoes)

    evasoes_docs = []

    for aluno_id in selecionados:
        data_evasao_date = faker.date_between(start_date='-3y', end_date='today')
        data_evasao_dt = datetime.combine(data_evasao_date, time.min)

        evasoes_docs.append({
            "id_evasao": faker.random_int(min=1, max=9999999),
            "id_aluno": aluno_id,
            "data_evasao": data_evasao_dt,
            "motivo": random.choice(motivos),
            "ano_letivo": data_evasao_date.year
        })

    col_evasoes.insert_many(evasoes_docs)
    print("✔ Evasões inseridas.")


# ====================================================================
# EXECUÇÃO
# ====================================================================
def run_all(db_conn):
    print("== INICIANDO POPULAÇÃO DO BANCO MONGODB     ==")
    print("==============================================")

    # Limpa coleções antes de inserir
    db_conn.get_collection("escolas").delete_many({})
    db_conn.get_collection("alunos").delete_many({})
    db_conn.get_collection("evasoes").delete_many({})

    popular_escolas(db_conn)
    popular_alunos(db_conn)
    popular_evasoes(db_conn)

    print("\n==        PROCESSO FINALIZADO              ==")

if __name__ == "__main__":
    print("==============================================")
    # Para execução direta, crie uma conexão aqui.
    # from conexion.db_connection import DBConnection
    # db = DBConnection(uri="mongodb://consulta:teste123@localhost:27017/", db_name="evasao")
    # run_all(db)
    print("\n==============================================")
