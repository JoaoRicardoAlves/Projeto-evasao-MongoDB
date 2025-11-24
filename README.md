# Sistema de Análise de Evasão Escolar

Aplicação de console em Python para gerenciar e analisar evasão escolar usando MongoDB. A inicialização é feita via Docker Compose e o banco é populado automaticamente com dados fictícios quando necessário.

---

### 📋 Índice

- ✨ Funcionalidades
- 📂 Estrutura do Projeto
- 📦 Pré‑requisitos
- 🚀 Execução com Docker
- 🔧 Execução manual
- 🧪 Comandos úteis

---

## ✨ Funcionalidades

- CRUD de escolas, alunos e registros de evasão.
- Relatórios em console:
  - Evasão detalhada (aluno + escola + motivo + data).
  - Total de evasões por motivo.
- Povoamento automático com dados fictícios (Faker) ao detectar banco vazio/incompleto.

## 📂 Estrutura do Projeto

```
projeto_evasao/
├── conexion/
│   └── db_connection.py      # Conexão MongoDB
├── controller/
│   ├── controller_aluno.py   # CRUD Aluno (Mongo)
│   ├── controller_escola.py  # CRUD Escola (Mongo)
│   └── controller_evasao.py  # CRUD Evasão (Mongo)
├── model/
│   ├── aluno.py              # Modelo Aluno
│   ├── escola.py             # Modelo Escola
│   └── evasao.py             # Modelo Evasão
├── reports/
│   └── relatorios.py         # Agregações e impressão de relatórios
├── utils/
│   ├── config.py             # Menus e utilidades
│   └── splash_screen.py      # Tela inicial com contagens
├── pipelines/                # Exemplos de pipelines (opcional)
├── principal.py              # Ponto de entrada
├── popular_banco.py          # Povoamento de dados (Mongo)
├── docker-compose.yml        # MongoDB (consulta/teste123)
└── start_docker_db.py        # Inicialização via Docker Compose
```

## 📦 Pré‑requisitos

- Python 3.11+ (recomendado)
- Docker e Docker Compose
- Dependências Python: `pymongo`, `Faker`

## 🚀 Execução com Docker

1) Crie e ative o ambiente virtual na raiz:

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
```

2) Instale dependências:

```bash
python -m pip install pymongo Faker
```

3) Inicie o banco (MongoDB) com Docker:

```bash
python start_docker_db.py
```

4) Rode a aplicação:

```bash
python principal.py
```

Durante a inicialização, se qualquer coleção estiver vazia, o sistema popula automaticamente o banco com dados fictícios.

## 🔧 Execução manual

Se preferir popular o banco sem abrir o menu interativo:

```bash
python -c "from conexion.db_connection import DBConnection; from popular_banco import run_all; db=DBConnection(uri='mongodb://consulta:teste123@localhost:27017/', db_name='evasao'); run_all(db)"
```

Depois, execute os relatórios diretamente:

```bash
python -c "from conexion.db_connection import DBConnection; from reports.relatorios import Relatorios; db=DBConnection(uri='mongodb://consulta:teste123@localhost:27017/', db_name='evasao'); r=Relatorios(db); r.gerar_relatorio_evasao_detalhada(); r.gerar_relatorio_evasao_por_motivo()"
```

## 🧪 Comandos úteis

- Verificar contagens:
  ```bash
  python -c "from conexion.db_connection import DBConnection; db=DBConnection(uri='mongodb://consulta:teste123@localhost:27017/', db_name='evasao'); print('Escolas:', db.get_collection('escolas').count_documents({})); print('Alunos:', db.get_collection('alunos').count_documents({})); print('Evasoes:', db.get_collection('evasoes').count_documents({}))"
  ```
- Reset rápido e repovoamento: apague as coleções e rode o povoamento novamente usando `popular_banco.py`.

---

Banco padrão (em `docker-compose.yml`): usuário `consulta`, senha `teste123`, porta `27017`, banco `evasao`.
