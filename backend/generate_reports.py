
import os
from datetime import datetime, timedelta
from src.models.user import db
from src.models.jewelry import Jewelry
from src.models.payment import Payment
from src.models.caixa import CaixaTransaction
from sqlalchemy import func

# Configurações do banco de dados (ajuste conforme necessário)
# db.init_app(app) deve ser chamado no main.py antes de usar db aqui

def generate_daily_sales_report():
    today = datetime.now().date()
    start_of_day = datetime.combine(today, datetime.min.time())
    end_of_day = datetime.combine(today, datetime.max.time())

    with db.session.no_autoflush: # Evita que o SQLAlchemy tente fazer flush automático
        total_sales = db.session.query(func.sum(Payment.valor)).filter(
            Payment.data >= start_of_day,
            Payment.data <= end_of_day
        ).scalar() or 0

        num_sales = db.session.query(Payment).filter(
            Payment.data >= start_of_day,
            Payment.data <= end_of_day
        ).count()

        report_content = f"Relatório de Vendas Diárias - {today.strftime('%d/%m/%Y')}\n\n"
        report_content += f"Total de Vendas: R$ {total_sales:.2f}\n"
        report_content += f"Número de Transações: {num_sales}\n"

        print(report_content)
        return report_content

def generate_stock_report():
    with db.session.no_autoflush:
        low_stock_items = Jewelry.query.filter(Jewelry.qmin > 0, Jewelry.qmin >= Jewelry.quantidade).all()

        report_content = "Relatório de Estoque Baixo\n\n"
        if low_stock_items:
            for item in low_stock_items:
                report_content += f"- Joia: {item.descricao} (ID: {item.idj}) - Quantidade Atual: {item.quantidade} - Mínimo: {item.qmin}\n"
        else:
            report_content += "Nenhum item com estoque baixo encontrado.\n"

        print(report_content)
        return report_content


# Exemplo de uso (para testes)
if __name__ == "__main__":
    # Este bloco só funcionaria se o ambiente Flask estivesse ativo
    # Para testar, você precisaria inicializar o db.init_app(app) e ter um app_context
    # Ex: from main import app, db
    # with app.app_context():
    #     generate_daily_sales_report()
    #     generate_stock_report()
    print("Execute este script dentro do contexto da aplicação Flask para gerar relatórios reais.")


