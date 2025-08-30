import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.models.report_history import ReportHistory

# O restante do seu código main.py viria aqui
# ... (mantendo o conteúdo original abaixo desta linha)

from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_caching import Cache
from datetime import datetime, timedelta
import pytz
import os
import json
from apscheduler.schedulers.background import BackgroundScheduler

# Importar blueprints que existem
from src.routes.jewelry import jewelry_bp
from src.routes.caixa import caixa_bp
from src.routes.payroll import payroll_bp
from src.routes.vales import vales_bp
from src.routes.orders import orders_bp
from src.routes.inventory import inventory_bp
from src.routes.employees import employees_bp
from src.routes.user import user_bp
from src.lua_module import lua_bp
from src.lua_module_enhanced import lua_enhanced_bp

# Importar modelos para que o SQLAlchemy os reconheça
from src.models.user import User
from src.models.employee import Employee
from src.models.jewelry import Jewelry
from src.models.caixa import CaixaTransaction
from src.models.payroll import Payroll
from src.models.vale import Vale
from src.models.order import Order
from src.models.inventory import Inventory
from src.models.client import Client
from src.models.supplier import Supplier
from src.models.product import Product
from src.models.report_history import ReportHistory

# Funções de backup e relatório
from backup_db import backup_database
from generate_reports import generate_daily_report, generate_weekly_report

app = Flask(__name__)
CORS(app) # Habilitar CORS para todas as rotas

# Configuração do banco de dados PostgreSQL
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "postgresql://joalheria:joalheria@localhost:5432/joalheria_db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Configuração do Flask-Caching com Redis
app.config["CACHE_TYPE"] = "RedisCache"
app.config["CACHE_REDIS_HOST"] = "localhost"
app.config["CACHE_REDIS_PORT"] = 6379
app.config["CACHE_REDIS_DB"] = 0
app.config["CACHE_REDIS_URL"] = "redis://localhost:6379/0"
app.config["CACHE_DEFAULT_TIMEOUT"] = 300 # 5 minutos de cache

cache = Cache(app)

# Configuração da SECRET_KEY
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "sua_chave_secreta_aqui") # Use uma variável de ambiente em produção

# Desativar modo debug em produção
app.config["DEBUG"] = os.getenv("FLASK_DEBUG", "False").lower() == "true"

# Registrar blueprints que existem
app.register_blueprint(jewelry_bp, url_prefix="/api/jewelry")
app.register_blueprint(caixa_bp, url_prefix="/api/caixa")
app.register_blueprint(payroll_bp, url_prefix="/api/payroll")
app.register_blueprint(vales_bp, url_prefix="/api/vales")
app.register_blueprint(orders_bp, url_prefix="/api/orders")
app.register_blueprint(inventory_bp, url_prefix="/api/inventory")
app.register_blueprint(employees_bp, url_prefix="/api/employees")
app.register_blueprint(user_bp, url_prefix="/api/user")
# Módulo relacionado ao sistema Lua
app.register_blueprint(lua_enhanced_bp, url_prefix="/api/lua_enhanced")

# Agendador de tarefas
scheduler = BackgroundScheduler()

# Agendar backup diário (ex: todo dia à 1h da manhã)
scheduler.add_job(func=backup_database, trigger="cron", hour=1, minute=0, args=[app])

# Agendar relatório diário (ex: todo dia às 2h da manhã)
scheduler.add_job(func=generate_daily_report, trigger="cron", hour=2, minute=0, args=[app])

# Agendar relatório semanal (ex: toda segunda-feira às 3h da manhã)
scheduler.add_job(func=generate_weekly_report, trigger="cron", day_of_week=0, hour=3, minute=0, args=[app])

scheduler.start()

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, host="0.0.0.0", port=5000)

