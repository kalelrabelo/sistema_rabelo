from flask import Blueprint, jsonify, request
from src.app import db
from src.models.financial import FinancialTransaction
from src.models.vale import Vale
from src.models.employee import Employee
from datetime import datetime, timedelta

lua_dashboard_bp = Blueprint("lua_dashboard", __name__)

# Módulo relacionado ao sistema Lua
def get_lua_financial_dashboard_data():
    try:
        period = request.args.get("period", "month")
        today = datetime.now()

        if period == "month":
            start_date = today.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        elif period == "week":
            start_date = today - timedelta(days=today.weekday())
            start_date = start_date.replace(hour=0, minute=0, second=0, microsecond=0)
        elif period == "day":
            start_date = today.replace(hour=0, minute=0, second=0, microsecond=0)
        else:
            start_date = datetime.min # No filter

        # Dados financeiros
        total_income = db.session.query(db.func.sum(FinancialTransaction.valor1)).filter(
            FinancialTransaction.grupo1 == "Receita",
            FinancialTransaction.data >= start_date
        ).scalar() or 0
        total_expenses = db.session.query(db.func.sum(FinancialTransaction.valor1)).filter(
            FinancialTransaction.grupo1 == "Despesa",
            FinancialTransaction.data >= start_date
        ).scalar() or 0
        net_profit = total_income + total_expenses # expenses are negative values

        # Dados de vales
        total_vales = db.session.query(db.func.sum(Vale.amount)).filter(
            Vale.date >= start_date
        ).scalar() or 0
        total_vales_count = Vale.query.filter(
            Vale.date >= start_date
        ).count()

        vales_by_employee = {}
        employees = Employee.query.all()
        for employee in employees:
            employee_vales = Vale.query.filter(
                Vale.employee_id == employee.id,
                Vale.date >= start_date
            ).all()
            if employee_vales:
                vales_by_employee[employee.name] = {
                    "total": sum(v.amount for v in employee_vales),
                    "count": len(employee_vales),
                    "vales": [{
                        "amount": v.amount,
                        "date": v.date.isoformat(),
                        "description": v.description
                    } for v in employee_vales]
                }

        return jsonify({
            "status": "success",
            "data": {
                "financial_summary": {
                    "total_income": total_income,
                    "total_expenses": abs(total_expenses),
                    "net_profit": net_profit,
                    "profit_margin": (net_profit / total_income * 100) if total_income else 0,
                    "period": period
                },
                "vale_report": {
                    "total_vales": abs(total_vales),
                    "total_count": total_vales_count,
                    "vales_by_employee": vales_by_employee,
                    "period": period,
                    "generated_at": datetime.now().isoformat()
                },
                "generated_at": datetime.now().isoformat()
            }
        })

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


