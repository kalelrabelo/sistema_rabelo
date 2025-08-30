
from src.models.employee import Employee
from src.models.user import db
from datetime import datetime
from src.main import app # Importar a instância do app Flask
from src.models.payroll import Payroll
from src.models.vale import Vale
from src.models.caixa import CaixaTransaction

# Exemplo de como adicionar um funcionário
def add_test_employee():
    with app.app_context(): # Usar o contexto da aplicação
        test_cpf = '123.456.789-00'
        test_name = 'João Silva'

        # Limpar tabelas relacionadas para garantir um teste limpo
        # Deletar na ordem inversa das dependências de chave estrangeira
        CaixaTransaction.query.delete()
        Vale.query.delete()
        Payroll.query.delete()
        Employee.query.delete()
        db.session.commit()
        print('Tabelas CaixaTransaction, Vale, Payroll e Employee limpas para teste.')

        new_employee = Employee(
            name=test_name,
            cpf=test_cpf,
            role='Vendedor',
            salary=2500.00,
            active=True
        )
        db.session.add(new_employee)
        db.session.commit()
        print(f'Funcionário {test_name} adicionado com sucesso! ID: {new_employee.id}')

        # Criar uma folha de pagamento inicial para o novo funcionário
        initial_payroll = Payroll(
            employee_id=new_employee.id,
            month=datetime.now().month,
            year=datetime.now().year,
            base_salary=new_employee.salary,
            total_vales=0.0,
            net_salary=new_employee.salary
        )
        db.session.add(initial_payroll)
        db.session.commit()
        print(f'Folha de pagamento inicial criada para {new_employee.name}.')

if __name__ == '__main__':
    add_test_employee()


