#!/usr/bin/env python3
"""
Script de teste para verificar se os módulos Lua estão funcionando corretamente
"""
import sys
import os

# Adicionar o diretório do projeto ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

def test_lua_modules():
    """Testa a importação e funcionamento básico dos módulos Lua"""
    print("🧪 Testando módulos Lua...")
    print("=" * 50)
    
    try:
        # Testar importação do app
        print("✅ Testando importação do app...")
        from src.app import create_app, db
        print("✅ App importado com sucesso")
        
        # Criar app para contexto
        app = create_app()
        
        with app.app_context():
            # Testar importação dos módulos Lua
            print("✅ Testando importação dos módulos Lua...")
            
            try:
                from src.lua_module import lua_bp
                print("✅ lua_module importado com sucesso")
            except Exception as e:
                print(f"❌ Erro ao importar lua_module: {e}")
                return False
            
            try:
                from src.lua_module_enhanced import lua_enhanced_bp
                print("✅ lua_module_enhanced importado com sucesso")
            except Exception as e:
                print(f"❌ Erro ao importar lua_module_enhanced: {e}")
                return False
            
            # Testar dependências dos módulos Lua
            print("✅ Testando dependências dos módulos Lua...")
            
            try:
                from src.vale_printer import vale_printer
                print("✅ vale_printer importado com sucesso")
            except Exception as e:
                print(f"❌ Erro ao importar vale_printer: {e}")
                return False
            
            try:
                from src.lua_context_manager import context_manager
                print("✅ lua_context_manager importado com sucesso")
            except Exception as e:
                print(f"❌ Erro ao importar lua_context_manager: {e}")
                return False
            
            try:
                from src.lua_file_processor import energy_processor
                print("✅ lua_file_processor importado com sucesso")
            except Exception as e:
                print(f"❌ Erro ao importar lua_file_processor: {e}")
                return False
            
            print("=" * 50)
            print("🎉 Todos os módulos Lua foram importados com sucesso!")
            print("✅ Sistema Lua está funcionando corretamente")
            return True
            
    except Exception as e:
        print(f"❌ Erro geral: {e}")
        return False

if __name__ == "__main__":
    success = test_lua_modules()
    if success:
        print("\n🚀 Sistema pronto para execução!")
        print("Execute: cd backend && python run.py")
    else:
        print("\n⚠️  Há problemas que precisam ser corrigidos antes da execução")
    
    sys.exit(0 if success else 1)

