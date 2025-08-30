import os
from flask import Flask, send_from_directory, send_file
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

# Instância única do banco de dados
db = SQLAlchemy()

def create_app():
    """Factory function para criar a aplicação Flask"""
    app = Flask(__name__, 
                static_folder=os.path.join(os.path.dirname(__file__), 'static'),
                instance_relative_config=True)
    
    # Configurações básicas
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'asdf#FGSgvasgf$5$WGT')
    
    # Configuração do banco de dados usando instance_path
    db_path = os.path.join(app.instance_path, 'joalheria.db')
    os.makedirs(app.instance_path, exist_ok=True)
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    
    # Habilitar CORS para todas as rotas
    CORS(app)
    
    # Inicializar extensões
    db.init_app(app)
    
    # Importar e registrar blueprints
    register_blueprints(app)
    
    # Configurar rotas para servir o frontend
    configure_frontend_routes(app)
    
    # Criar tabelas e inicializar dados
    with app.app_context():
        db.create_all()
        # Inicializar usuários admin se necessário
        try:
            from src.init_admin_users import init_admin_users
            init_admin_users(app)
        except ImportError:
            pass
    
    return app

def register_blueprints(app):
    """Registra todos os blueprints disponíveis"""
    
    # Lista de blueprints para registrar
    blueprints_to_register = [
        ('src.routes.user', 'user_bp'),
        ('src.routes.jewelry', 'jewelry_bp'),
        ('src.routes.materials', 'materials_bp'),
        ('src.routes.patterns', 'patterns_bp'),
        ('src.routes.patterns_enhanced', 'patterns_enhanced_bp'),
        ('src.routes.stones', 'stones_bp'),
        ('src.routes.dashboard', 'dashboard_bp'),
        ('src.routes.employees', 'employees_bp'),
        ('src.routes.vales', 'vales_bp'),
        ('src.routes.payments', 'payments_bp'),
        ('src.routes.payroll', 'payroll_bp'),
        ('src.routes.caixa', 'caixa_bp'),
        ('src.routes.orders', 'orders_bp'),
        ('src.routes.inventory', 'inventory_bp'),
        ('src.routes.costs', 'costs_bp'),
        ('src.routes.notas', 'notas_bp'),
        ('src.routes.financial', 'financial_bp'),
        ('src.routes.lua_dashboard', 'lua_dashboard_bp'),
        # Módulos Lua reativados
        ('src.lua_module', 'lua_bp'),
        ('src.lua_module_enhanced', 'lua_enhanced_bp'),
    ]
    
    for module_name, blueprint_name in blueprints_to_register:
        try:
            module = __import__(module_name, fromlist=[blueprint_name])
            blueprint = getattr(module, blueprint_name)
            app.register_blueprint(blueprint, url_prefix="/api")
            print(f"✅ Blueprint registrado: {blueprint_name}")
        except (ImportError, AttributeError) as e:
            print(f"⚠️  Erro ao registrar blueprint {blueprint_name}: {e}")

def configure_frontend_routes(app):
    """Configura as rotas para servir o frontend React"""
    
    @app.route('/')
    def index():
        """Serve o index.html do frontend"""
        try:
            return send_file(os.path.join(app.static_folder, 'index.html'))
        except Exception:
            return "Frontend não encontrado. Execute o build do frontend e copie os arquivos para backend/src/static/", 404
    
    @app.route('/<path:path>')
    def serve_static_files(path):
        """Serve arquivos estáticos ou redireciona para o index.html"""
        static_file_path = os.path.join(app.static_folder, path)
        if os.path.exists(static_file_path):
            return send_from_directory(app.static_folder, path)
        else:
            # Para roteamento do React, serve o index.html
            try:
                return send_file(os.path.join(app.static_folder, 'index.html'))
            except Exception:
                return "Frontend não encontrado. Execute o build do frontend e copie os arquivos para backend/src/static/", 404

