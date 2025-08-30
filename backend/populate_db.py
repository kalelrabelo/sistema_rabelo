from src.models.user import db
from src.models.financial import FinancialTransaction, ProductionReport, AdvancedOrder, DiscountTable, CostCalculation
from src.models.vale import Vale
from src.models.employee import Employee
from datetime import datetime, timedelta
from main import app

with app.app_context():
    # Limpar dados existentes (opcional, para testes)
    db.session.query(FinancialTransaction).delete()
    db.session.query(ProductionReport).delete()
    db.session.query(AdvancedOrder).delete()
    db.session.query(DiscountTable).delete()
    db.session.query(CostCalculation).delete()
    db.session.query(Vale).delete()
    db.session.commit()

    ft1 = FinancialTransaction(data=datetime.now(), mes=datetime.now().month, ano=datetime.now().year, valor1=15000.00, valor2=5000.00, descricao='Vendas de joias', grupo1='Receita', grupo2='Vendas')
    ft2 = FinancialTransaction(data=datetime.now(), mes=datetime.now().month, ano=datetime.now().year, valor1=-2000.00, valor2=0.00, descricao='Aluguel da loja', grupo1='Despesa', grupo2='Custos Fixos')
    ft3 = FinancialTransaction(data=datetime.now(), mes=datetime.now().month, ano=datetime.now().year, valor1=-3000.00, valor2=0.00, descricao='Compra de materiais', grupo1='Despesa', grupo2='Custos Variáveis')
    ft4 = FinancialTransaction(data=datetime.now(), mes=datetime.now().month, ano=datetime.now().year, valor1=7000.00, valor2=0.00, descricao='Vendas de anéis', grupo1='Receita', grupo2='Vendas')
    ft5 = FinancialTransaction(data=datetime.now(), mes=datetime.now().month, ano=datetime.now().year, valor1=-1500.00, valor2=0.00, descricao='Marketing', grupo1='Despesa', grupo2='Marketing')
    db.session.add_all([ft1, ft2, ft3, ft4, ft5])

    # Adicionar vales de exemplo
    vale1 = Vale(employee_id=employee1.id, amount=-100.00, date=datetime.now() - timedelta(days=5), description='Adiantamento')
    vale2 = Vale(employee_id=employee1.id, amount=-50.00, date=datetime.now() - timedelta(days=10), description='Transporte')
    vale3 = Vale(employee_id=employee2.id, amount=-200.00, date=datetime.now() - timedelta(days=3), description='Emergência')
    db.session.add_all([vale1, vale2, vale3])

    # Adicionar relatórios de produção de exemplo
    pr1 = ProductionReport(lugar='Oficina', assunto='Produção Semanal', mensagem='Produção de 10 anéis e 5 colares.', autor='Maria Oliveira')
    db.session.add(pr1)

    # Adicionar ordens avançadas de exemplo
    ao1 = AdvancedOrder(idc=1, data_encomenda=datetime.now(), modo_encomenda='Online', pessoala='Cliente A', pessoaaqui='Vendedor B', praco=datetime.now() + timedelta(days=30), estado_encomenda='Em Produção', desconto_encomenda=10.0, valor_total_encomenda='R$5000.00')
    db.session.add(ao1)

    # Adicionar tabela de descontos de exemplo
    dt1 = DiscountTable(soma=1000.00, desconto=0.05)
    dt2 = DiscountTable(soma=5000.00, desconto=0.10)
    db.session.add_all([dt1, dt2])

    # Adicionar cálculo de custo de exemplo
    cc1 = CostCalculation(ano=datetime.now().year, mes=datetime.now().month, empregados=2, horas_por_semana=40, rs_por_hora=50.00)
    db.session.add(cc1)

    db.session.commit()
    print("Dados de exemplo inseridos com sucesso!")


