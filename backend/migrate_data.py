
import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from datetime import datetime

from src.models.user import db, User
from src.models.jewelry import Jewelry
from src.models.material import Material
from src.models.pattern import Pattern
from src.models.pattern_image import PatternImage
from src.models.stone import Stone
from src.models.employee import Employee
from src.models.vale import Vale
from src.models.payment import Payment
from src.models.caixa import CaixaCategory, CaixaTransaction
from src.models.payroll import Payroll
from src.models.order import Order
from src.models.inventory import Inventory
from src.models.cost import Cost, Profit
from src.models.nota import Nota
from src.models.imposto import Imposto
from src.models.financial import FinancialTransaction, ProductionReport, AdvancedOrder, DiscountTable, CostCalculation

# Configuração do banco de dados SQLite (origem)
sqlite_db_path = os.path.join(os.path.dirname(__file__), 'src', 'database', 'app.db')
sqlite_engine = create_engine(f'sqlite:///{sqlite_db_path}')
SQLiteSession = sessionmaker(bind=sqlite_engine)

# Configuração do banco de dados PostgreSQL (destino)
postgresql_url = os.environ.get("DATABASE_URL", "postgresql://joalheria:joalheria@localhost/joalheria_db")
postgresql_engine = create_engine(postgresql_url)
PostgreSQLSession = sessionmaker(bind=postgresql_engine)

def migrate_table(Model, sqlite_session, postgresql_session):
    print(f"Migrando dados da tabela {Model.__tablename__}...")
    try:
        data_to_migrate = sqlite_session.query(Model).all()
        for item in data_to_migrate:
            # Criar uma nova instância do modelo para o PostgreSQL
            new_item_data = {c.name: getattr(item, c.name) for c in item.__table__.columns if c.name != 'id'}

            # Tratamento especial para CaixaTransaction.date
            if Model == CaixaTransaction and 'date' in new_item_data:
                date_str = str(new_item_data['date'])
                try:
                    # Tenta parsear como datetime completo
                    new_item_data['date'] = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S.%f')
                except ValueError:
                    try:
                        # Tenta parsear como date (sem tempo)
                        new_item_data['date'] = datetime.strptime(date_str, '%Y-%m-%d')
                    except ValueError:
                        print(f"Aviso: Não foi possível parsear a data '{date_str}' para CaixaTransaction. Usando data atual.")
                        new_item_data['date'] = datetime.now()

            new_item = Model(**new_item_data)
            postgresql_session.add(new_item)
        postgresql_session.commit()
        print(f"{len(data_to_migrate)} registros migrados para {Model.__tablename__}.")
    except Exception as e:
        postgresql_session.rollback()
        print(f"Erro ao migrar tabela {Model.__tablename__}: {e}")

def main():
    sqlite_session = SQLiteSession()
    postgresql_session = PostgreSQLSession()

    try:
        # Criar tabelas no PostgreSQL se não existirem
        print("Criando tabelas no PostgreSQL...")
        db.metadata.create_all(postgresql_engine)
        print("Tabelas criadas/verificadas no PostgreSQL.")

        # Ordem de migração é importante devido a chaves estrangeiras
        # Comece com tabelas sem dependências ou com dependências mínimas
        migrate_table(User, sqlite_session, postgresql_session)
        migrate_table(Employee, sqlite_session, postgresql_session)
        migrate_table(Material, sqlite_session, postgresql_session)
        migrate_table(Stone, sqlite_session, postgresql_session)
        migrate_table(Jewelry, sqlite_session, postgresql_session)
        migrate_table(Pattern, sqlite_session, postgresql_session)
        migrate_table(PatternImage, sqlite_session, postgresql_session)
        migrate_table(CaixaCategory, sqlite_session, postgresql_session)
        migrate_table(CaixaTransaction, sqlite_session, postgresql_session)
        migrate_table(Vale, sqlite_session, postgresql_session)
        migrate_table(Payment, sqlite_session, postgresql_session)
        migrate_table(Payroll, sqlite_session, postgresql_session)
        migrate_table(Order, sqlite_session, postgresql_session)
        migrate_table(Inventory, sqlite_session, postgresql_session)
        migrate_table(Cost, sqlite_session, postgresql_session)
        migrate_table(Profit, sqlite_session, postgresql_session)
        migrate_table(Nota, sqlite_session, postgresql_session)
        migrate_table(Imposto, sqlite_session, postgresql_session)
        migrate_table(FinancialTransaction, sqlite_session, postgresql_session)
        migrate_table(ProductionReport, sqlite_session, postgresql_session)
        migrate_table(AdvancedOrder, sqlite_session, postgresql_session)
        migrate_table(DiscountTable, sqlite_session, postgresql_session)
        migrate_table(CostCalculation, sqlite_session, postgresql_session)

        print("Migração de dados concluída com sucesso!")

    except Exception as e:
        print(f"Erro geral na migração: {e}")
    finally:
        sqlite_session.close()
        postgresql_session.close()

if __name__ == '__main__':
    main()


