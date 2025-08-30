#!/usr/bin/env python3
"""
Arquivo principal para executar a aplicação Flask
"""
import os
import sys

# Adicionar o diretório do projeto ao path
sys.path.insert(0, os.path.dirname(__file__))

from src.app import create_app

def main():
    """Função principal para executar a aplicação"""
    app = create_app()
    
    # Configurações de execução
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    host = os.getenv('FLASK_HOST', '0.0.0.0')
    port = int(os.getenv('FLASK_PORT', 5000))
    
    print("=" * 60)
    print("🚀 SISTEMA DE JOALHERIA RABELO - BACKEND INICIADO")
    print("=" * 60)
    print(f"✅ Servidor rodando em: http://{host}:{port}")
    print(f"✅ Modo debug: {debug}")
    print(f"✅ Banco de dados: {app.config['SQLALCHEMY_DATABASE_URI']}")
    print("=" * 60)
    
    app.run(debug=debug, host=host, port=port)

if __name__ == '__main__':
    main()

