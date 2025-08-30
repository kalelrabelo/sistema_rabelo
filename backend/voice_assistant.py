# backend/src/voice_assistant.py

from flask import Blueprint, request, jsonify
from datetime import datetime
import json
import re

# Importar módulos existentes
from src.lua_module_enhanced import execute_action
from src.models.user import db

voice_assistant_bp = Blueprint("voice_assistant", __name__)

# Histórico de comandos de voz
voice_history = []

def process_voice_command(command_text):
    """Processar comando de voz e executar ação correspondente"""
    try:
        # Limpar e normalizar o comando
        command = command_text.lower().strip()
        
        # Log do comando recebido
        print(f"🎤 Comando de voz recebido: {command}")
        
        # Remover palavras de ativação comuns
# CORREÇÃO LUA: Ponto da IA 'Lua' - Núcleo/integrador da IA potencial; local para aplicar correções de orquestração/memória.
        for word in activation_words:
            command = command.replace(word, '').strip()
        
        # Processar comandos específicos de voz
        if not command:
            return {
                'status': 'error',
                'message': 'Comando vazio. Tente novamente.',
                'action': 'none'
            }
        
        # Comandos de navegação por voz
        if any(word in command for word in ['abrir', 'ir para', 'navegar']):
            return handle_navigation_command(command)
        
        # Comandos de consulta rápida
        if any(word in command for word in ['quanto', 'qual', 'como está']):
            return handle_query_command(command)
        
        # Comandos de ação direta
        if any(word in command for word in ['adicionar', 'criar', 'registrar', 'cadastrar']):
            return handle_action_command(command)
        
        # Usar o sistema existente para outros comandos
        result = execute_action(command)
        
        # Registrar no histórico
        voice_history.append({
            'timestamp': datetime.now().isoformat(),
            'command': command_text,
            'processed_command': command,
            'result': result,
            'type': 'voice'
        })
        
        return result
        
    except Exception as e:
        error_result = {
            'status': 'error',
            'message': f'Erro ao processar comando de voz: {str(e)}',
            'action': 'error'
        }
        
        # Registrar erro no histórico
        voice_history.append({
            'timestamp': datetime.now().isoformat(),
            'command': command_text,
            'result': error_result,
            'type': 'voice_error'
        })
        
        return error_result

def handle_navigation_command(command):
    """Processar comandos de navegação"""
    navigation_map = {
        'joias': {'page': 'joias', 'message': 'Navegando para a página de joias'},
        'estoque': {'page': 'estoque', 'message': 'Navegando para o estoque'},
        'funcionários': {'page': 'funcionarios', 'message': 'Navegando para funcionários'},
        'funcionarios': {'page': 'funcionarios', 'message': 'Navegando para funcionários'},
        'vales': {'page': 'vales', 'message': 'Navegando para vales'},
        'caixa': {'page': 'caixa', 'message': 'Navegando para o caixa'},
        'relatórios': {'page': 'dashboard', 'message': 'Navegando para relatórios'},
        'relatorios': {'page': 'dashboard', 'message': 'Navegando para relatórios'},
        'clientes': {'page': 'clientes', 'message': 'Navegando para clientes'},
        'padrões': {'page': 'padroes', 'message': 'Navegando para padrões'},
        'padroes': {'page': 'padroes', 'message': 'Navegando para padrões'}
    }
    
    for keyword, nav_info in navigation_map.items():
        if keyword in command:
            return {
                'status': 'success',
                'message': nav_info['message'],
                'action': 'navigate',
                'data': {'page': nav_info['page']}
            }
    
    return {
        'status': 'error',
        'message': 'Página não encontrada. Tente: joias, estoque, funcionários, vales, caixa, relatórios, clientes ou padrões.',
        'action': 'none'
    }

def handle_query_command(command):
    """Processar comandos de consulta"""
    try:
        # Consultas sobre funcionários
        if 'funcionário' in command or 'funcionario' in command:
            from src.models.employee import Employee
            count = Employee.query.count()
            return {
                'status': 'success',
                'message': f'Há {count} funcionários cadastrados no sistema.',
                'action': 'info',
                'data': {'count': count, 'type': 'employees'}
            }
        
        # Consultas sobre vales
        if 'vale' in command:
            from src.models.vale import Vale
            count = Vale.query.count()
            total = db.session.query(db.func.sum(Vale.amount)).scalar() or 0
            return {
                'status': 'success',
                'message': f'Há {count} vales cadastrados, totalizando R$ {total:.2f}.',
                'action': 'info',
                'data': {'count': count, 'total': total, 'type': 'vales'}
            }
        
        # Consultas sobre estoque
        if 'estoque' in command:
            from src.models.inventory import Inventory
            count = Inventory.query.count()
            return {
                'status': 'success',
                'message': f'Há {count} itens no estoque.',
                'action': 'info',
                'data': {'count': count, 'type': 'inventory'}
            }
        
        return {
            'status': 'error',
            'message': 'Consulta não reconhecida. Tente perguntar sobre funcionários, vales ou estoque.',
            'action': 'none'
        }
        
    except Exception as e:
        return {
            'status': 'error',
            'message': f'Erro ao processar consulta: {str(e)}',
            'action': 'error'
        }

def handle_action_command(command):
    """Processar comandos de ação direta"""
    # Extrair valores monetários do comando
    money_pattern = r'(?:r\$|reais?)\s*(\d+(?:[.,]\d{2})?)'
    money_match = re.search(money_pattern, command)
    
    # Extrair nomes do comando
    name_pattern = r'(?:para|de)\s+([a-záàâãéèêíìîóòôõúùûç\s]+?)(?:\s+(?:de|r\$|reais?|valor|no)|\s*$)'
    name_match = re.search(name_pattern, command)
    
    if 'vale' in command and money_match and name_match:
        amount = float(money_match.group(1).replace(',', '.'))
        name = name_match.group(1).strip().title()
        
        return {
            'status': 'success',
            'message': f'Vale de R$ {amount:.2f} para {name} será registrado.',
            'action': 'create_vale',
            'data': {'amount': amount, 'employee_name': name}
        }
    
    return {
        'status': 'error',
        'message': 'Comando de ação não reconhecido. Tente: "adicionar vale de R$ 300 para João".',
        'action': 'none'
    }

@voice_assistant_bp.route('/voice/process', methods=['POST'])
def process_voice():
    """Endpoint para processar comandos de voz"""
    try:
        data = request.get_json()
        command = data.get('command', '').strip()
        
        if not command:
            return jsonify({
                'status': 'error',
                'message': 'Comando vazio'
            }), 400
        
        result = process_voice_command(command)
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Erro interno: {str(e)}'
        }), 500

@voice_assistant_bp.route('/voice/history', methods=['GET'])
def get_voice_history():
    """Endpoint para obter histórico de comandos de voz"""
    try:
        # Retornar últimos 50 comandos
        recent_history = voice_history[-50:] if len(voice_history) > 50 else voice_history
        
        return jsonify({
            'status': 'success',
            'history': recent_history,
            'total': len(voice_history)
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Erro ao buscar histórico: {str(e)}'
        }), 500

@voice_assistant_bp.route('/voice/clear-history', methods=['POST'])
def clear_voice_history():
    """Endpoint para limpar histórico de comandos de voz"""
    try:
        global voice_history
        voice_history = []
        
        return jsonify({
            'status': 'success',
            'message': 'Histórico de comandos de voz limpo com sucesso'
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Erro ao limpar histórico: {str(e)}'
        }), 500

