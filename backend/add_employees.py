from src.models.user import db
from src.models.employee import Employee
from main import app

with app.app_context():
    employees_to_add = [
        Employee(id=12, name='Francisco Antonio Rabelo Rabelo', cpf='111.111.111-12', role='Vendedor', salary=2500.0, active=True),
        Employee(id=26, name='Josemir Rabelo Josa', cpf='222.222.222-26', role='Vendedor', salary=2460.8, active=True),
        Employee(id=28, name='Raimundo Nonato Carneiro Fernandes Pacato', cpf='333.333.333-28', role='Vendedor', salary=2214.5, active=True),
        Employee(id=65, name='Antonio Darvin Araújo Rabelo Darvin', cpf='444.444.444-65', role='Vendedor', salary=2000.0, active=True),
        Employee(id=234, name='Raimundo Nonato Prudencio de Sousa Nonato Prudencio', cpf='555.555.555-34', role='Vendedor', salary=350.0, active=True)
    ]
    for emp in employees_to_add:
        existing_employee = Employee.query.get(emp.id)
        if existing_employee:
            print(f"Funcionário com ID {emp.id} já existe. Atualizando...")
            existing_employee.name = emp.name
            existing_employee.cpf = emp.cpf
            existing_employee.role = emp.role
            existing_employee.salary = emp.salary
            existing_employee.active = emp.active
        else:
            db.session.add(emp)
    db.session.commit()
    print("Funcionários adicionados/atualizados com sucesso!")


