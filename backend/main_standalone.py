#!/usr/bin/env python3
import os
import sys
import threading
import time
import webbrowser
from pathlib import Path

# Adicionar o diretório src ao path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.insert(0, src_dir)

# Importar a aplicação Flask
from src.main import app

def open_browser():
    """Abre o navegador após um pequeno delay"""
    time.sleep(2)
    webbrowser.open('http://127.0.0.1:5000')

if __name__ == '__main__':
    print("Iniciando Sistema de Gerenciamento de Joalheria...")
    print("Servidor rodando em: http://127.0.0.1:5000")
    print("Pressione Ctrl+C para sair")
    
    # Abrir navegador em thread separada
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Iniciar servidor Flask
    try:
        app.run(host='127.0.0.1', port=5000, debug=False)
    except KeyboardInterrupt:
        print("\nEncerrando aplicação...")
        sys.exit(0)

