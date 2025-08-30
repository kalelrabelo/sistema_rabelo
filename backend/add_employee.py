from src.models.employee import Employee, db
from src.main import app

with app.app_context():
    employee = Employee(name='João', role='Vendedor', cpf='123.456.789-00', salary=2000.00)
    db.session.add(employee)
    db.session.commit()
    print('Funcionário João adicionado.')

