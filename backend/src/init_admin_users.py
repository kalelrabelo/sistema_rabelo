from src.models.user import User, db
from flask import Flask
import os

def init_admin_users(app):
    """Inicializa os usuários administradores padrão do sistema"""
    with app.app_context():
        # Verificar se já existem usuários
        existing_users = User.query.count()
        
        if existing_users == 0:
            # Criar usuários administradores padrão
            admin_users = [
                {
                    'username': 'rabelo',
                    'email': 'rabelo@joalheria.com',
                    'password': 'rabeloce',
                    'is_admin': True
                },
                {
                    'username': 'lucia',
                    'email': 'lucia@joalheria.com',
                    'password': 'luciace',
                    'is_admin': True
                },
                {
                    'username': 'darvin',
                    'email': 'darvin@joalheria.com',
                    'password': 'darvince',
                    'is_admin': True
                }
            ]
            
            for user_data in admin_users:
                user = User(
                    username=user_data['username'],
                    email=user_data['email'],
                    is_admin=user_data['is_admin']
                )
                user.set_password(user_data['password'])
                db.session.add(user)
            
            db.session.commit()
            print("✅ Usuários administradores criados com sucesso!")
        else:
            print("ℹ️ Usuários já existem no sistema.")

if __name__ == '__main__':
    # Para executar standalone
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), '..', 'database', 'app.db')}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    
    with app.app_context():
        db.create_all()
        init_admin_users(app)

