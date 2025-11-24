# Faz inicialização do banco, e confere se inicialização foi bem sucedida
import subprocess
from pathlib import Path
import time

ROOT = Path(__file__).parent
DOCKER_COMPOSE_FILES = ["docker-compose.yml", "docker-compose.yaml"]#busca o arquivo contendo as informações para acessar o DB

def start_docker_compose():
    for file_name in DOCKER_COMPOSE_FILES:
        file_path = ROOT / file_name
        if file_path.exists():
            print(f"Iniciando o banco de dados usando {file_name}...")
            # Tenta iniciar os serviços
            result = subprocess.run(["docker", "compose", "-f", str(file_path), "up", "-d"], capture_output=True, text=True)
            
            if result.returncode != 0:
                print("Falha ao executar 'docker compose up'.")
                print("Erro:", result.stderr)
                return False

            # Verifica se o contêiner 'evasao_db' está em execução
            check_result = subprocess.run(["docker", "ps", "-q", "-f", "name=evasao_db"], capture_output=True, text=True)
            if check_result.stdout.strip():
                print("Banco de dados iniciado com sucesso!")
                return True
            else:
                print("O contêiner do banco de dados 'evasao_db' não está em execução. Verifique os logs do Docker.")
                return False
                
    print("Arquivo docker-compose.yml não encontrado na raiz do projeto.")
    return False

if __name__ == "__main__":#Cria função a ser importada no main
    if start_docker_compose():
        print("Aguardando inicialização do banco de dados...")
        time.sleep(5)
        print("Banco de dados deve estar pronto para uso!")
