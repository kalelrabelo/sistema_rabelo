
import os
import subprocess
from datetime import datetime

# Configurações do banco de dados (ajuste conforme necessário)
DB_NAME = os.environ.get("DB_NAME", "joalheria_db")
DB_USER = os.environ.get("DB_USER", "joalheria")
DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_PORT = os.environ.get("DB_PORT", "5432")

# Diretório para salvar os backups
BACKUP_DIR = os.path.join(os.path.dirname(__file__), "backups")
os.makedirs(BACKUP_DIR, exist_ok=True)

def run_backup():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = os.path.join(BACKUP_DIR, f"joalheria_db_backup_{timestamp}.sql")

    try:
        # Comando pg_dump para backup
        command = [
            "pg_dump",
            "-h", DB_HOST,
            "-p", DB_PORT,
            "-U", DB_USER,
            "-F", "p", # Formato plain-text
            "-d", DB_NAME,
            "-f", backup_file
        ]

        # Definir a variável de ambiente PGPASSWORD se o usuário tiver senha
        # Ex: os.environ["PGPASSWORD"] = "sua_senha_aqui"

        print(f"Iniciando backup do banco de dados {DB_NAME} para {backup_file}...")
        subprocess.run(command, check=True)
        print("Backup concluído com sucesso!")
    except subprocess.CalledProcessError as e:
        print(f"Erro ao executar o backup: {e}")
        print(f"Saída do erro: {e.stderr}")
    except FileNotFoundError:
        print("Erro: pg_dump não encontrado. Certifique-se de que o PostgreSQL client está instalado e no PATH.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    run_backup()


