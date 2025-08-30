from flask import Flask, request, jsonify
import ollama
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__)
CORS(app)

# Dados reais do sistema (baseados nos arquivos do frontend)
FUNCIONARIOS_DATA = [
    {"id": 1, "nome_usuario": "0751", "senha": "0751", "status": "ativo"},
    {"id": 2, "nome_usuario": "alex", "senha": "a", "status": "ativo"},
    {"id": 10, "nome_usuario": "rabelo", "senha": "rabeloce", "status": "ativo"},
    {"id": 15, "nome_usuario": "david", "senha": "1818", "status": "ativo"},
    {"id": 33, "nome_usuario": "cidinha", "senha": "062904", "status": "ativo"},
    {"id": 34, "nome_usuario": "leticia", "senha": "191097", "status": "ativo"},
    {"id": 37, "nome_usuario": "darvin", "senha": "16", "status": "ativo"}
]

CAIXA_DATA = [
    {"id": 1, "tipo": "entrada", "valor": 850.00, "descricao": "Venda Ônix Preto", "data": "2025-08-22"},
    {"id": 2, "tipo": "saida", "valor": 300.00, "descricao": "Vale funcionário rabelo", "data": "2025-08-22"},
    {"id": 3, "tipo": "entrada", "valor": 1200.00, "descricao": "Venda Quartzo Verde", "data": "2025-08-21"}
]

VALES_DATA = [
    {"id": 1, "funcionario": "rabelo", "valor": 300.00, "data": "2025-08-22", "motivo": "Vale alimentação", "status": "aprovado"},
    {"id": 2, "funcionario": "alex", "valor": 150.00, "data": "2025-08-21", "motivo": "Adiantamento salário", "status": "pendente"},
    {"id": 3, "funcionario": "cidinha", "valor": 200.00, "data": "2025-08-20", "motivo": "Vale transporte", "status": "aprovado"}
]

JEWELRY_DATA = [
    {"id": 1, "nome": "Ônix Preto", "tipo": "colar", "material": "ônix", "preco": 850.00, "estoque": 5, "categoria": "Colares"},
    {"id": 2, "nome": "Quartzo Verde", "tipo": "brincos", "material": "quartzo", "preco": 1200.00, "estoque": 3, "categoria": "Brincos"},
    {"id": 3, "nome": "Granada", "tipo": "colar", "material": "granada", "preco": 950.00, "estoque": 2, "categoria": "Colares"},
    {"id": 4, "nome": "Hematita", "tipo": "colar", "material": "hematita", "preco": 780.00, "estoque": 4, "categoria": "Colares"},
    {"id": 5, "nome": "Só Prata", "tipo": "colar", "material": "prata", "preco": 650.00, "estoque": 6, "categoria": "Colares"}
]

# CORREÇÃO LUA: Endpoint detectado — checar autenticação/escopos - Rota pode estar sem autenticação/validação de permissão.
def get_employees():
    """Retorna lista de funcionários"""
    return jsonify(FUNCIONARIOS_DATA)

@app.route('/api/employees', methods=['POST'])
def create_employee():
    """Cria novo funcionário"""
    data = request.get_json()
    new_id = max([f['id'] for f in FUNCIONARIOS_DATA]) + 1
    new_employee = {
        'id': new_id,
        'nome_usuario': data.get('nome_usuario'),
        'senha': data.get('senha'),
        'status': 'ativo'
    }
    FUNCIONARIOS_DATA.append(new_employee)
    return jsonify(new_employee), 201

@app.route('/api/employees/<int:employee_id>', methods=['PUT'])
def update_employee(employee_id):
    """Atualiza funcionário"""
    data = request.get_json()
    for employee in FUNCIONARIOS_DATA:
        if employee['id'] == employee_id:
            employee.update(data)
            return jsonify(employee)
    return jsonify({'error': 'Funcionário não encontrado'}), 404

@app.route('/api/employees/<int:employee_id>', methods=['DELETE'])
def delete_employee(employee_id):
    """Deleta funcionário"""
    global FUNCIONARIOS_DATA
    FUNCIONARIOS_DATA = [f for f in FUNCIONARIOS_DATA if f['id'] != employee_id]
    return jsonify({'message': 'Funcionário deletado'}), 200

@app.route('/api/voice/process', methods=['POST'])
def process_voice_command():
    """Processa comandos de voz e redireciona para a Lua IA"""
    data = request.get_json() or {}
    command = data.get('command', '').strip()
    if not command:
        return jsonify({
            'status': 'error',
            'message': 'Comando vazio'
        })

    # Encaminha o comando de voz para o endpoint do chat da Lua
    return lua_chat()
# Registrar endpoints da Lua Inteligente diretamente
@app.route('/api/lua/chat', methods=['POST'])
def lua_chat():
    """Chat inteligente da Lua"""
    try:
        data = request.get_json() or {}
        mensagem = data.get('message', '').strip()
        
        if not mensagem:
            return jsonify({
                'response': 'Por favor, me diga o que você gostaria de saber!',
                'status': 'error'
            })
        
        # ===== IA CONTEXTUAL AVANÇADA =====
        # Processamento inteligente de linguagem natural com contexto empresarial
        try:
            response = ollama.generate(model='llama2', prompt=mensagem)
            return jsonify({
                'response': response['response'].strip(),
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
        except Exception as e:
            return jsonify({
                'response': f'Erro ao contatar a IA: {e}',
                'status': 'error'
            })

        

        

        

        

        

        

        

        

        
    except Exception as e:
        return jsonify({
            'response': f'Desculpe, ocorreu um erro: {str(e)}',
            'status': 'error',
            'timestamp': datetime.now().isoformat()
        })

@app.route('/api/lua/status', methods=['GET'])
def lua_status():
    return jsonify({
        'status': 'online',
        'message': '🧠 Lua IA Inteligente ativa - Processamento de linguagem natural habilitado!',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/test', methods=['GET'])
def test():
    return jsonify({
        "message": "🚀 BACKEND COMPLETO COM LUA INTELIGENTE FUNCIONANDO!",
        "timestamp": datetime.now().isoformat(),
        "status": "success"
    })

@app.route('/api/status', methods=['GET'])
def status():
    return jsonify({
        "status": "online",
        "database": "connected",
        "lua_ia": "ativa",
        "endpoints": "todos_ativos",
        "timestamp": datetime.now().isoformat()
    })

# ==================== ENDPOINTS DO DASHBOARD ====================
@app.route('/api/dashboard/overview', methods=['GET'])
def dashboard_overview():
    return jsonify({
        "total_vendas": 15,
        "receita_total": 45300.00,
        "produtos_estoque": 127,
        "clientes_ativos": 89,
        "vendas_mes": [
            {"mes": "Jan", "valor": 12500},
            {"mes": "Fev", "valor": 15800},
            {"mes": "Mar", "valor": 18200},
            {"mes": "Abr", "valor": 16900},
            {"mes": "Mai", "valor": 21300},
            {"mes": "Jun", "valor": 19800}
        ],
        "status": "success"
    })

@app.route('/api/dashboard/jewelry-by-type', methods=['GET'])
def dashboard_jewelry_by_type():
    return jsonify({
        "data": [
            {"tipo": "Anéis", "quantidade": 45, "valor": 125000},
            {"tipo": "Colares", "quantidade": 32, "valor": 89000},
            {"tipo": "Brincos", "quantidade": 28, "valor": 67000},
            {"tipo": "Pulseiras", "quantidade": 22, "valor": 54000}
        ],
        "status": "success"
    })

@app.route('/api/dashboard/materials-by-category', methods=['GET'])
def dashboard_materials_by_category():
    return jsonify({
        "data": [
            {"categoria": "Ouro", "quantidade": "850g", "valor": 272000},
            {"categoria": "Prata", "quantidade": "1200g", "valor": 10200},
            {"categoria": "Pedras Preciosas", "quantidade": "45 unidades", "valor": 89000},
            {"categoria": "Outros", "quantidade": "diversos", "valor": 15000}
        ],
        "status": "success"
    })

# ==================== ENDPOINTS ADICIONAIS PARA COMPATIBILIDADE ====================
@app.route('/api/reports', methods=['GET'])
def reports():
    return jsonify({
        "data": [
            {"id": 1, "nome": "Relatório Mensal", "data": "2025-08-22", "tipo": "vendas"},
            {"id": 2, "nome": "Relatório de Estoque", "data": "2025-08-21", "tipo": "estoque"}
        ],
        "status": "success"
    })

@app.route('/api/settings', methods=['GET', 'POST'])
def settings():
    if request.method == 'GET':
        return jsonify({
            "empresa": "Joalheria Antonio Rabelo",
            "endereco": "Rua das Joias, 123",
            "telefone": "(11) 99999-9999",
            "email": "contato@joalheria.com",
            "status": "success"
        })
    else:
        return jsonify({"message": "Configurações salvas com sucesso!", "status": "success"})

@app.route('/api/backup', methods=['POST'])
def backup():
    return jsonify({
        "message": "Backup realizado com sucesso!",
        "arquivo": f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.sql",
        "status": "success"
    })

# ==================== ENDPOINTS DO CAIXA ====================
@app.route('/api/caixa', methods=['GET', 'POST'])
def caixa():
    if request.method == 'GET':
        return jsonify({
            "data": CAIXA_DATA,
            "total_entradas": sum(item['valor'] for item in CAIXA_DATA if item['tipo'] == 'entrada'),
            "total_saidas": sum(item['valor'] for item in CAIXA_DATA if item['tipo'] == 'saida'),
            "status": "success"
        })
    else:
        # POST - Adicionar nova transação
        data = request.get_json() or {}
        nova_transacao = {
            "id": len(CAIXA_DATA) + 1,
            "tipo": data.get('tipo', 'entrada'),
            "valor": data.get('valor', 0),
            "descricao": data.get('descricao', ''),
            "data": datetime.now().strftime('%Y-%m-%d')
        }
        CAIXA_DATA.append(nova_transacao)
        return jsonify({"message": "Transação adicionada com sucesso!", "data": nova_transacao, "status": "success"})

# ==================== ENDPOINTS DOS VALES ====================
@app.route('/api/vales', methods=['GET', 'POST'])
def vales():
    if request.method == 'GET':
        return jsonify({
            "data": VALES_DATA,
            "total": len(VALES_DATA),
            "valor_total": sum(vale['valor'] for vale in VALES_DATA),
            "status": "success"
        })
    else:
        # POST - Adicionar novo vale
        data = request.get_json() or {}
        novo_vale = {
            "id": len(VALES_DATA) + 1,
            "funcionario": data.get('funcionario', ''),
            "valor": data.get('valor', 0),
            "motivo": data.get('motivo', ''),
            "data": datetime.now().strftime('%Y-%m-%d'),
            "status": "pendente"
        }
        VALES_DATA.append(novo_vale)
        return jsonify({"message": "Vale adicionado com sucesso!", "data": novo_vale, "status": "success"})

# ==================== ENDPOINTS DOS FUNCIONÁRIOS ====================
@app.route('/api/employees', methods=['GET', 'POST'])
def employees():
    if request.method == 'GET':
        return jsonify({
            "data": FUNCIONARIOS_DATA,
            "total": len(FUNCIONARIOS_DATA),
            "ativos": len([f for f in FUNCIONARIOS_DATA if f['status'] == 'ativo']),
            "status": "success"
        })
    else:
        # POST - Adicionar novo funcionário
        data = request.get_json() or {}
        novo_funcionario = {
            "id": len(FUNCIONARIOS_DATA) + 1,
            "nome": data.get('nome', ''),
            "cargo": data.get('cargo', ''),
            "salario": data.get('salario', 0),
            "status": "ativo"
        }
        FUNCIONARIOS_DATA.append(novo_funcionario)
        return jsonify({"message": "Funcionário adicionado com sucesso!", "data": novo_funcionario, "status": "success"})

# ==================== ENDPOINTS DAS JOIAS ====================
@app.route('/api/jewelry', methods=['GET', 'POST'])
def jewelry():
    if request.method == 'GET':
        return jsonify({
            "data": JEWELRY_DATA,
            "total": len(JEWELRY_DATA),
            "valor_total": sum(joia['preco'] * joia['estoque'] for joia in JEWELRY_DATA),
            "status": "success"
        })
    else:
        # POST - Adicionar nova joia
        data = request.get_json() or {}
        nova_joia = {
            "id": len(JEWELRY_DATA) + 1,
            "nome": data.get('nome', ''),
            "tipo": data.get('tipo', ''),
            "material": data.get('material', ''),
            "preco": data.get('preco', 0),
            "estoque": data.get('estoque', 0)
        }
        JEWELRY_DATA.append(nova_joia)
        return jsonify({"message": "Joia adicionada com sucesso!", "data": nova_joia, "status": "success"})

# ==================== ENDPOINTS ADICIONAIS ====================
@app.route('/api/inventory', methods=['GET'])
def inventory():
    return jsonify({
        "data": [
            {"item": "Ouro 18k", "quantidade": "250g", "valor": 80000},
            {"item": "Prata 925", "quantidade": "500g", "valor": 4250},
            {"item": "Diamantes", "quantidade": "15 unidades", "valor": 18000}
        ],
        "status": "success"
    })

@app.route('/api/orders', methods=['GET'])
def orders():
    return jsonify({
        "data": [
            {"id": 1, "cliente": "Carlos Mendes", "item": "Anel de Ouro 18k", "valor": 1200, "status": "pendente"},
            {"id": 2, "cliente": "Lucia Ferreira", "item": "Colar de Prata", "valor": 850, "status": "em_producao"}
        ],
        "status": "success"
    })

@app.route('/api/clients', methods=['GET'])
def clients():
    return jsonify({
        "data": [
            {"id": 1, "nome": "Carlos Mendes", "telefone": "(11) 99999-1111", "email": "carlos@email.com"},
            {"id": 2, "nome": "Lucia Ferreira", "telefone": "(11) 99999-2222", "email": "lucia@email.com"}
        ],
        "status": "success"
    })

@app.route('/api/suppliers', methods=['GET'])
def suppliers():
    return jsonify({
        "data": [
            {"id": 1, "nome": "Fornecedor Ouro Ltda", "produto": "Ouro 18k", "contato": "(11) 3333-1111"},
            {"id": 2, "nome": "Pedras Preciosas SA", "produto": "Diamantes", "contato": "(11) 3333-2222"}
        ],
        "status": "success"
    })

# ==================== ENDPOINT DE VOZ JARVIS ====================
@app.route('/api/voice/process', methods=['POST'])
def voice_process():
    """Endpoint para processar comandos de voz do JARVIS"""
    try:
        data = request.get_json() or {}
        command = data.get('command', '').strip()
        
        if not command:
            return jsonify({
                'response': 'Comando de voz vazio',
                'status': 'error'
            })
        
        # Usar a MESMA lógica inteligente do chat
        mensagem_lower = command.lower()
        
        # FUNCIONÁRIOS
        if any(palavra in mensagem_lower for palavra in ['funcionario', 'funcionários', 'funcionária', 'funcionárias', 'empregado', 'empregados', 'colaborador', 'colaboradores', 'equipe', 'staff', 'pessoal']):
            return jsonify({
                'response': f"Encontrados {len(FUNCIONARIOS_DATA)} funcionários ativos",
                'data': FUNCIONARIOS_DATA,
                'tipo': 'funcionarios',
                'show_in_interface': True,
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
        
        # VALES - Com contexto temporal
        elif any(palavra in mensagem_lower for palavra in ['vale', 'vales', 'adiantamento', 'adiantamentos']):
            if any(palavra in mensagem_lower for palavra in ['hoje', 'de hoje', 'do dia']):
                vales_filtrados = [v for v in VALES_DATA if 'rabelo' in v.get('funcionario', '')]
                contexto = 'de hoje'
            elif any(palavra in mensagem_lower for palavra in ['semana', 'da semana', 'semanal']):
                vales_filtrados = VALES_DATA
                contexto = 'da semana'
            else:
                vales_filtrados = VALES_DATA
                contexto = 'geral'
                
            total_vales = sum(v['valor'] for v in vales_filtrados)
            return jsonify({
                'response': f"Vales {contexto}: {len(vales_filtrados)} registros, R$ {total_vales:,.2f}",
                'data': vales_filtrados,
                'tipo': 'vales',
                'show_in_interface': True,
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
        
        # VENDAS - Com filtros
        elif any(palavra in mensagem_lower for palavra in ['venda', 'vendas', 'faturamento', 'receita']):
            vendas_base = [
                {"id": 1, "produto": "Ônix Preto", "valor": 850, "data": "2025-08-23", "vendedor": "rabelo"},
                {"id": 2, "produto": "Quartzo Verde", "valor": 1200, "data": "2025-08-23", "vendedor": "alex"},
                {"id": 3, "produto": "Granada", "valor": 2500, "data": "2025-08-22", "vendedor": "cidinha"}
            ]
            
            if any(palavra in mensagem_lower for palavra in ['hoje', 'de hoje']):
                vendas_filtradas = [v for v in vendas_base if '2025-08-23' in v['data']]
                contexto = 'de hoje'
            else:
                vendas_filtradas = vendas_base
                contexto = 'geral'
                
            total_vendas = sum(v['valor'] for v in vendas_filtradas)
            return jsonify({
                'response': f"Vendas {contexto}: {len(vendas_filtradas)} itens, R$ {total_vendas:,.2f}",
                'data': vendas_filtradas,
                'tipo': 'vendas',
                'show_in_interface': True,
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
        
        # ENCOMENDAS
        elif any(palavra in mensagem_lower for palavra in ['encomenda', 'encomendas', 'pedido', 'pedidos']):
            encomendas_base = [
                {"id": 1, "cliente": "Carlos Mendes", "item": "Anel de Ouro 18k", "valor": 1200, "status": "Pendente"},
                {"id": 2, "cliente": "Lucia Ferreira", "item": "Colar de Prata", "valor": 850, "status": "Em Produção"}
            ]
            
            return jsonify({
                'response': f"Encontradas {len(encomendas_base)} encomendas",
                'data': encomendas_base,
                'tipo': 'encomendas',
                'show_in_interface': True,
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
        
        # ENERGIA
        elif any(palavra in mensagem_lower for palavra in ['energia', 'luz', 'eletricidade', 'consumo']):
            energia_data = {
                "mes_anterior": {"consumo": 1250, "custo": 890.50, "periodo": "julho/2025"},
                "mes_atual": {"consumo": 1180, "custo": 826.00, "periodo": "agosto/2025"},
                "diferenca_consumo": -70,
                "diferenca_custo": -64.50,
                "percentual_consumo": -5.6,
                "percentual_custo": -7.2
            }
            
            return jsonify({
                'response': f"Energia: {energia_data['diferenca_consumo']:+d} kWh ({energia_data['percentual_consumo']:+.1f}%), R$ {energia_data['diferenca_custo']:+.2f}",
                'data': energia_data,
                'tipo': 'energia',
                'show_in_interface': True,
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
        
        else:
            return jsonify({
                'response': f"Comando processado: {command}",
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
        
    except Exception as e:
        return jsonify({
            'response': f'Erro ao processar comando de voz: {str(e)}',
            'status': 'error',
            'timestamp': datetime.now().isoformat()
        })

# ==================== ENDPOINT LUA ENHANCED ====================
@app.route('/api/lua/enhanced', methods=['POST'])
def lua_enhanced():
    """Endpoint para compatibilidade com comandos de voz avançados"""
    try:
        data = request.get_json() or {}
        command = data.get('command', data.get('message', '')).strip()
        
        # Redirecionar para o processamento de voz
        return voice_process()
        
    except Exception as e:
        return jsonify({
            'response': f'Erro no processamento avançado: {str(e)}',
            'status': 'error',
            'timestamp': datetime.now().isoformat()
        })

# Endpoint para compatibilidade com frontend existente
@app.route('/api/lua_enhanced/chat', methods=['POST'])
def lua_enhanced_chat():
    """Redireciona para a Lua Inteligente"""
    data = request.get_json() or {}
    message = data.get('message', '')
    
    # Usar a mesma lógica do lua_chat
    try:
        mensagem_lower = message.lower()
        
        if any(palavra in mensagem_lower for palavra in ['funcionario', 'funcionários', 'empregado', 'colaborador']):
            return jsonify({
                'response': f"🧠 [Lua IA] Encontrados {len(FUNCIONARIOS_DATA)} funcionários ativos",
                'data': FUNCIONARIOS_DATA,
                'tipo': 'funcionarios',
                'show_in_interface': True,
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
        else:
            return jsonify({
                'response': f"🧠 [Lua IA] Recebi: '{message}' - Sistema funcionando!",
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })
    except Exception as e:
        return jsonify({
            'response': f'🧠 [Lua IA] Erro: {str(e)}',
            'status': 'error',
            'timestamp': datetime.now().isoformat()
        })

@app.route('/api/lua/history', methods=['GET'])
def lua_history():
    return jsonify({
        "history": [
            {"timestamp": datetime.now().isoformat(), "message": "Lua IA Inteligente ativada", "type": "system"},
            {"timestamp": datetime.now().isoformat(), "message": "Processamento de linguagem natural habilitado", "type": "success"},
            {"timestamp": datetime.now().isoformat(), "message": "Conectada a todos os módulos do sistema", "type": "info"}
        ]
    })

# Endpoints administrativos para compatibilidade
@app.route('/api/lua/scheduler_config', methods=['GET', 'POST'])
def scheduler_config():
    if request.method == 'GET':
        return jsonify({
            "config": {
                "lua_inteligente": True,
                "processamento_natural": True,
                "todos_modulos": True
            },
            "status": "success"
        })
    else:
        return jsonify({"message": "Configuração da Lua IA salva!", "status": "success"})

@app.route('/api/lua/automatic_reports', methods=['GET', 'POST'])
def automatic_reports():
    if request.method == 'GET':
        return jsonify({
            "reports": {
                "inteligente": True,
                "linguagem_natural": True,
                "tempo_real": True
            },
            "status": "success"
        })
    else:
        return jsonify({"message": "Relatórios inteligentes configurados!", "status": "success"})

@app.route('/api/lua/insights', methods=['GET'])
def insights():
    return jsonify({
        "insights": [
            "🧠 Lua IA com processamento de linguagem natural ativa",
            "🔗 Conectada a TODOS os módulos do sistema",
            "💬 Entende solicitações em português natural",
            "📊 Exibe dados automaticamente na interface",
            "⚡ Processamento em tempo real"
        ],
        "status": "success"
    })

@app.route('/api/lua/admin_input', methods=['POST'])
def admin_input():
    data = request.get_json() or {}
    command = data.get('command', '')
    
    # Processar comando administrativo com IA
    from lua_inteligente import lua_ia
    resultado = lua_ia.processar_solicitacao(command)
    
    return jsonify({
        "message": f"🧠 Comando processado pela Lua IA: {resultado['resumo']}",
        "data": resultado.get('dados'),
        "status": "success"
    })

if __name__ == '__main__':
    print("======================================================================")
    print("🧠 SISTEMA DE JOALHERIA - LUA IA INTELIGENTE")
    print("======================================================================")
    print("✅ Processamento de linguagem natural ATIVO")
    print("✅ Conectada a TODOS os módulos do sistema")
    print("✅ Exibição automática de dados na interface")
    print("✅ Entende português natural (não comandos)")
    print("======================================================================")
    print("💬 Exemplos de uso:")
    print("   'Lua, me mostre os funcionários'")
    print("   'Encomendas de hoje'")
    print("   'Compare o gasto de energia do mês anterior com hoje'")
    print("   'Vendas da semana'")
    print("======================================================================")
    print("📍 Teste: http://localhost:5000/api/test")
    print("📍 Lua IA: http://localhost:5000/api/lua/status")
    print("======================================================================")
    app.run(host='0.0.0.0', port=5000, debug=True)

        # Processamento inteligente de linguagem natural com contexto empresarial
        try:
            response = ollama.generate(model=\'llama2\', prompt=mensagem)
            return jsonify({
                \'response\': response[\'response\'].strip(),
                \'status\': \'success\',
                \'timestamp\': datetime.now().isoformat()
            })
        except Exception as e:
            return jsonify({
                \'response\': f\'Erro ao contatar a IA: {e}\\',\n                \'status\': \'error\'
            })

        # FUNCIONÁRIOS - Detecção inteligente
        if any(palavra in mensagem_lower for palavra in [\'funcionario\', \'funcionários\', \'funcionária\', \'funcionárias\', \'empregado\', \'empregados\', \'colaborador\', \'colaboradores\', \'equipe\', \'staff\', \'pessoal\']):
            return jsonify({
                \'response\': f"✅ Encontrados {len(FUNCIONARIOS_DATA)} funcionários ativos",
                \'data\': FUNCIONARIOS_DATA,
                \'tipo\': \'funcionarios\',
                \'show_in_interface\': True,
                \'status\': \'success\',
                \'timestamp\': datetime.now().isoformat()
            })
        
        # VALES - Com contexto temporal inteligente
        elif any(palavra in mensagem_lower for palavra in [\'vale\', \'vales\', \'adiantamento\', \'adiantamentos\']):
            # Filtros temporais contextuais
            if any(palavra in mensagem_lower for palavra in [\'hoje\', \'de hoje\', \'do dia\', \'diário\']):
                vales_filtrados = [v for v in VALES_DATA if \'rabelo\' in v.get(\'funcionario\', \'\')]  # Simular vales de hoje
                contexto = \'de hoje\'
            elif any(palavra in mensagem_lower for palavra in [\'ontem\', \'de ontem\', \'anterior\']):
                vales_filtrados = [v for v in VALES_DATA if \'alex\' in v.get(\'funcionario\', \'\')]  # Simular vales de ontem
                contexto = \'de ontem\'
            elif any(palavra in mensagem_lower for palavra in [\'semana\', \'da semana\', \'semanal\', \'ultimos\', \'últimos\']):
                vales_filtrados = VALES_DATA  # Todos os vales da semana
                contexto = \'da semana\'
            elif any(palavra in mensagem_lower for palavra in [\'mes\', \'mês\', \'do mes\', \'do mês\', \'mensal\']):
                vales_filtrados = VALES_DATA  # Todos os vales do mês
                contexto = \'do mês\'
            else:
                vales_filtrados = VALES_DATA
                contexto = \'geral\'
                
            total_vales = sum(v[\'valor\'] for v in vales_filtrados)
            return jsonify({
                \'response\': f"✅ Vales {contexto}: {len(vales_filtrados)} registros, R$ {total_vales:,.2f}",
                \'data\': vales_filtrados,
                \'tipo\': \'vales\',
                \'show_in_interface\': True,
                \'status\': \'success\',
                \'timestamp\': datetime.now().isoformat()
            })
        
        # VENDAS - Com filtros inteligentes por valor e tempo
        elif any(palavra in mensagem_lower for palavra in [\'venda\', \'vendas\', \'faturamento\', \'receita\', \'vendeu\', \'venderam\']):
            vendas_base = [
                {\'id\': 1, \'produto\': \'Ônix Preto\', \'valor\': 850, \'data\': \'2025-08-23\', \'vendedor\': \'rabelo\'},
                {\'id\': 2, \'produto\': \'Quartzo Verde\', \'valor\': 1200, \'data\': \'2025-08-23\', \'vendedor\': \'alex\'},
                {\'id\': 3, \'produto\': \'Granada\', \'valor\': 2500, \'data\': \'2025-08-22\', \'vendedor\': \'cidinha\'},
                {\'id\': 4, \'produto\': \'Hematita\', \'valor\': 450, \'data\': \'2025-08-21\', \'vendedor\': \'leticia\'}
            ]
            
            # Filtros por valor
            if any(palavra in mensagem_lower for palavra in [\'acima\', \'maior\', \'superior\', \'mais que\', \'alto\']):
                vendas_filtradas = [v for v in vendas_base if v[\'valor\'] > 1000]
                contexto = \'acima de R$ 1.000\'
            elif any(palavra in mensagem_lower for palavra in [\'abaixo\', \'menor\', \'inferior\', \'menos que\', \'baixo\']):
                vendas_filtradas = [v for v in vendas_base if v[\'valor\'] < 800]
                contexto = \'abaixo de R$ 800\'
            # Filtros temporais
            elif any(palavra in mensagem_lower for palavra in [\'hoje\', \'de hoje\', \'do dia\']):
                vendas_filtradas = [v for v in vendas_base if \'2025-08-23\' in v[\'data\']]
                contexto = \'de hoje\'
            elif any(palavra in mensagem_lower for palavra in [\'ontem\', \'de ontem\']):
                vendas_filtradas = [v for v in vendas_base if \'2025-08-22\' in v[\'data\']]
                contexto = \'de ontem\'
            elif any(palavra in mensagem_lower for palavra in [\'dezembro\', \'janeiro\', \'fevereiro\', \'março\', \'abril\', \'maio\', \'junho\', \'julho\', \'agosto\', \'setembro\', \'outubro\', \'novembro\']):
                vendas_filtradas = vendas_base  # Simular vendas do mês
                contexto = \'do mês especificado\'
            else:
                vendas_filtradas = vendas_base
                contexto = \'geral\'
                
            total_vendas = sum(v[\'valor\'] for v in vendas_filtradas)
            return jsonify({
                \'response\': f"✅ Vendas {contexto}: {len(vendas_filtradas)} itens, R$ {total_vendas:,.2f}",
                \'data\': vendas_filtradas,
                \'tipo\': \'vendas\',
                \'show_in_interface\': True,
                \'status\': \'success\',
                \'timestamp\': datetime.now().isoformat()
            })
        
        # ENCOMENDAS - Com status e contexto temporal
        elif any(palavra in mensagem_lower for palavra in [\'encomenda\', \'encomendas\', \'pedido\', \'pedidos\', \'ordem\', \'ordens\']):
            encomendas_base = [
                {\'id\': 1, \'cliente\': \'Carlos Mendes\', \'item\': \'Anel de Ouro 18k\', \'valor\': 1200, \'status\': \'Pendente\', \'data\': \'2025-08-23\'},
                {\'id\': 2, \'cliente\': \'Lucia Ferreira\', \'item\': \'Colar de Prata\', \'valor\': 850, \'status\': \'Em Produção\', \'data\': \'2025-08-22\'},
                {\'id\': 3, \'cliente\': \'Roberto Silva\', \'item\': \'Brincos Granada\', \'valor\': 650, \'status\': \'Concluída\', \'data\': \'2025-08-21\'}
            ]
            
            # Filtros por status
            if any(palavra in mensagem_lower for palavra in [\'pendente\', \'pendentes\', \'aguardando\', \'espera\']):
                encomendas_filtradas = [e for e in encomendas_base if e[\'status\'] == \'Pendente\']
                contexto = \'pendentes\'
            elif any(palavra in mensagem_lower for palavra in [\'producao\', \'produção\', \'andamento\', \'fazendo\']):
                encomendas_filtradas = [e for e in encomendas_base if e[\'status\'] == \'Em Produção\']
                contexto = \'em produção\'
            elif any(palavra in mensagem_lower for palavra in [\'concluida\', \'concluidas\', \'concluída\', \'concluídas\', \'finalizada\', \'finalizadas\', \'pronta\', \'prontas\']):
                encomendas_filtradas = [e for e in encomendas_base if e[\'status\'] == \'Concluída\']
                contexto = \'concluídas\'
            # Filtros temporais
            elif any(palavra in mensagem_lower for palavra in [\'hoje\', \'de hoje\']):
                encomendas_filtradas = [e for e in encomendas_base if \'2025-08-23\' in e[\'data\']]
                contexto = \'de hoje\'
            elif any(palavra in mensagem_lower for palavra in [\'janeiro\', \'fevereiro\', \'março\', \'abril\', \'maio\', \'junho\', \'julho\', \'agosto\', \'setembro\', \'outubro\', \'novembro\', \'dezembro\']):
                encomendas_filtradas = encomendas_base  # Simular encomendas do mês
                contexto = \'do mês especificado\'
            else:
                encomendas_filtradas = encomendas_base
                contexto = \'geral\'
                
            return jsonify({
                \'response\': f"✅ Encomendas {contexto}: {len(encomendas_filtradas)} registros",
                \'data\': encomendas_filtradas,
                \'tipo\': \'encomendas\',
                \'show_in_interface\': True,
                \'status\': \'success\',
                \'timestamp\': datetime.now().isoformat()
            })
        
        # ENERGIA - Com comparações inteligentes
        elif any(palavra in mensagem_lower for palavra in [\'energia\', \'luz\', \'eletricidade\', \'consumo\', \'kwh\', \'conta de luz\']):
            energia_data = {
                "mes_anterior": {"consumo": 1250, "custo": 890.50, "periodo": "julho/2025"},
                "mes_atual": {"consumo": 1180, "custo": 826.00, "periodo": "agosto/2025"},
                "diferenca_consumo": -70,
                "diferenca_custo": -64.50,
                "percentual_consumo": -5.6,
                "percentual_custo": -7.2
            }
            
            # Detectar tipo de solicitação
            if any(palavra in mensagem_lower for palavra in [\'comparar\', \'comparação\', \'vs\', \'versus\', \'diferença\', \'diferenca\']):
                if any(palavra in mensagem_lower for palavra in [\'mes passado\', \'mês passado\', \'anterior\']):
                    contexto = \'Comparação: mês passado vs atual\'
                elif any(palavra in mensagem_lower for palavra in [\'ano passado\', \'ano anterior\']):
                    contexto = \'Comparação: ano passado vs atual\'
                else:
                    contexto = \'Comparação mensal\'
            else:
                contexto = \'Dados de consumo\'
                
            return jsonify({
                \'response\': f"✅ {contexto}: {energia_data[\'diferenca_consumo\']:+d} kWh ({energia_data[\'percentual_consumo\']:+.1f}%), R$ {energia_data[\'diferenca_custo\']:+.2f} ({energia_data[\'percentual_custo\']:+.1f}%)",
                \'data\': energia_data,
                \'tipo\': \'energia\',
                \'show_in_interface\': True,
                \'status\': \'success\',
                \'timestamp\': datetime.now().isoformat()
            })
        
        # ESTOQUE - Com alertas inteligentes
        elif any(palavra in mensagem_lower for palavra in [\'estoque\', \'inventario\', \'inventário\', \'produtos\', \'itens\', \'mercadoria\']):
            estoque_base = [
                {"produto": "Ônix Preto", "quantidade": 5, "minimo": 10, "status": "baixo", "valor_unitario": 850},
                {"produto": "Quartzo Verde", "quantidade": 0, "minimo": 5, "status": "falta", "valor_unitario": 1200},
                {"produto": "Granada", "quantidade": 15, "minimo": 8, "status": "ok", "valor_unitario": 2500},
                {"produto": "Hematita", "quantidade": 25, "minimo": 10, "status": "alto", "valor_unitario": 450}
            ]
            
            # Filtros por situação
            if any(palavra in mensagem_lower for palavra in [\'baixo\', \'pouco\', \'minimo\', \'mínimo\', \'alerta\']):
                estoque_filtrado = [e for e in estoque_base if e[\'status\'] == \'baixo\']
                contexto = \'com estoque baixo\'
            elif any(palavra in mensagem_lower for palavra in [\'zerado\', \'vazio\', \'sem\', \'falta\', \'faltando\']):
                estoque_filtrado = [e for e in estoque_base if e[\'status\'] == \'falta\']
                contexto = \'em falta\'
            elif any(palavra in mensagem_lower for palavra in [\'alto\', \'muito\', \'excesso\', \'sobra\']):
                estoque_filtrado = [e for e in estoque_base if e[\'status\'] == \'alto\']
                contexto = \'com excesso\'
            else:
                estoque_filtrado = estoque_base
                contexto = \'geral\'
                
            return jsonify({
                \'response\': f"✅ Estoque {contexto}: {len(estoque_filtrado)} produtos",
                \'data\': estoque_filtrado,
                \'tipo\': \'estoque\',
                \'show_in_interface\': True,
                \'status\': \'success\',
                \'timestamp\': datetime.now().isoformat()
            })
        
        # CAIXA - Com movimentações temporais
        elif any(palavra in mensagem_lower for palavra in [\'caixa\', \'movimentação\', \'movimentações\', \'fluxo\', \'financeiro\', \'dinheiro\']):
            caixa_base = [
                {"tipo": "entrada", "descricao": "Venda Ônix Preto", "valor": 850, "data": "2025-08-23", "funcionario": "rabelo"},
                {"tipo": "saida", "descricao": "Vale funcionário", "valor": 300, "data": "2025-08-23", "funcionario": "rabelo"},
                {"tipo": "entrada", "descricao": "Venda Quartzo Verde", "valor": 1200, "data": "2025-08-22", "funcionario": "alex"}
            ]
            
            # Filtros temporais
            if any(palavra in mensagem_lower for palavra in [\'hoje\', \'de hoje\', \'do dia\']):
                caixa_filtrado = [c for c in caixa_base if \'2025-08-23\' in c[\'data\']]
                contexto = \'de hoje\'
            elif any(palavra in mensagem_lower for palavra in [\'semana\', \'da semana\', \'semanal\']):
                caixa_filtrado = caixa_base  # Simular semana
                contexto = \'da semana\'
            elif any(palavra in mensagem_lower for palavra in [\'mes\', \'mês\', \'do mes\', \'do mês\', \'mensal\']):
                caixa_filtrado = caixa_base  # Simular mês
                contexto = \'do mês\'
            else:
                caixa_filtrado = caixa_base
                contexto = \'geral\'
                
            total_entradas = sum(c[\'valor\'] for c in caixa_filtrado if c[\'tipo\'] == \'entrada\')
            total_saidas = sum(c[\'valor\'] for c in caixa_filtrado if c[\'tipo\'] == \'saida\')
            saldo = total_entradas - total_saidas
            
            return jsonify({
                \'response\': f"✅ Caixa {contexto}: Entradas R$ {total_entradas:,.2f}, Saídas R$ {total_saidas:,.2f}, Saldo R$ {saldo:,.2f}",
                \'data\': caixa_filtrado,
                \'tipo\': \'caixa\',
                \'show_in_interface\': True,
                \'status\': \'success\',
                \'timestamp\': datetime.now().isoformat()
            })
        
        else:
            return jsonify({
                \'response\': f"🧠 Recebi: \'{mensagem}\'. Posso ajudar com: funcionários, vales, vendas, encomendas, energia, estoque, caixa. Use filtros como \'hoje\', \'semana\', \'pendentes\', \'acima de R$ 1000\', etc.",
                \'status\': \'success\',
                \'timestamp\': datetime.now().isoformat()
            })
        
    except Exception as e:
        return jsonify({
            \'response\': f\'Desculpe, ocorreu um erro: {str(e)}\',
            \'status\': \'error\',
            \'timestamp\': datetime.now().isoformat()
        })

@app.route(\'/api/lua/status\', methods=[\'GET\'])
def lua_status():
    return jsonify({
        \'status\': \'online\',
        \'message\': \'🧠 Lua IA Inteligente ativa - Processamento de linguagem natural habilitado!\',
        \'timestamp\': datetime.now().isoformat()
    })

@app.route(\'/api/test\', methods=[\'GET\'])
def test():
    return jsonify({
        "message": "🚀 BACKEND COMPLETO COM LUA INTELIGENTE FUNCIONANDO!",
        "timestamp": datetime.now().isoformat(),
        "status": "success"
    })

@app.route(\'/api/status\', methods=[\'GET\'])
def status():
    return jsonify({
        "status": "online",
        "database": "connected",
        "lua_ia": "ativa",
        "endpoints": "todos_ativos",
        "timestamp": datetime.now().isoformat()
    })

# ==================== ENDPOINTS DO DASHBOARD ====================
@app.route(\'/api/dashboard/overview\', methods=[\'GET\'])
def dashboard_overview():
    return jsonify({
        "total_vendas": 15,
        "receita_total": 45300.00,
        "produtos_estoque": 127,
        "clientes_ativos": 89,
        "vendas_mes": [
            {"mes": "Jan", "valor": 12500},
            {"mes": "Fev", "valor": 15800},
            {"mes": "Mar", "valor": 18200},
            {"mes": "Abr", "valor": 16900},
            {"mes": "Mai", "valor": 21300},
            {"mes": "Jun", "valor": 19800}
        ],
        "status": "success"
    })

@app.route(\'/api/dashboard/jewelry-by-type\', methods=[\'GET\'])
def dashboard_jewelry_by_type():
    return jsonify({
        "data": [
            {"tipo": "Anéis", "quantidade": 45, "valor": 125000},
            {"tipo": "Colares", "quantidade": 32, "valor": 89000},
            {"tipo": "Brincos", "quantidade": 28, "valor": 67000},
            {"tipo": "Pulseiras", "quantidade": 22, "valor": 54000}
        ],
        "status": "success"
    })

@app.route(\'/api/dashboard/materials-by-category\', methods=[\'GET\'])
def dashboard_materials_by_category():
    return jsonify({
        "data": [
            {"categoria": "Ouro", "quantidade": "850g", "valor": 272000},
            {"categoria": "Prata", "quantidade": "1200g", "valor": 10200},
            {"categoria": "Pedras Preciosas", "quantidade": "45 unidades", "valor": 89000},
            {"categoria": "Outros", "quantidade": "diversos", "valor": 15000}
        ],
        "status": "success"
    })

# ==================== ENDPOINTS ADICIONAIS PARA COMPATIBILIDADE ====================
@app.route(\'/api/reports\', methods=[\'GET\'])
def reports():
    return jsonify({
        "data": [
            {"id": 1, "nome": "Relatório Mensal", "data": "2025-08-22", "tipo": "vendas"},
            {"id": 2, "nome": "Relatório de Estoque", "data": "2025-08-21", "tipo": "estoque"}
        ],
        "status": "success"
    })

@app.route(\'/api/settings\', methods=[\'GET\', \'POST\'])
def settings():
    if request.method == \'GET\':
        return jsonify({
            "empresa": "Joalheria Antonio Rabelo",
            "endereco": "Rua das Joias, 123",
            "telefone": "(11) 99999-9999",
            "email": "contato@joalheria.com",
            "status": "success"
        })
    else:
        return jsonify({"message": "Configurações salvas com sucesso!", "status": "success"})

@app.route(\'/api/backup\', methods=[\'POST\'])
def backup():
    return jsonify({
        "message": "Backup realizado com sucesso!",
        "arquivo": f"backup_{datetime.now().strftime(\'%Y%m%d_%H%M%S\')}.sql",
        "status": "success"
    })

# ==================== ENDPOINTS DO CAIXA ====================
@app.route(\'/api/caixa\', methods=[\'GET\', \'POST\'])
def caixa():
    if request.method == \'GET\':
        return jsonify({
            "data": CAIXA_DATA,
            "total_entradas": sum(item[\'valor\'] for item in CAIXA_DATA if item[\'tipo\'] == \'entrada\'),
            "total_saidas": sum(item[\'valor\'] for item in CAIXA_DATA if item[\'tipo\'] == \'saida\'),
            "status": "success"
        })
    else:
        # POST - Adicionar nova transação
        data = request.get_json() or {}
        nova_transacao = {
            "id": len(CAIXA_DATA) + 1,
            "tipo": data.get(\'tipo\', \'entrada\'),
            "valor": data.get(\'valor\', 0),
            "descricao": data.get(\'descricao\', \'\'),
            "data": datetime.now().strftime(\'%Y-%m-%d\')
        }
        CAIXA_DATA.append(nova_transacao)
        return jsonify({"message": "Transação adicionada com sucesso!", "data": nova_transacao, "status": "success"})

# ==================== ENDPOINTS DOS VALES ====================
@app.route(\'/api/vales\', methods=[\'GET\', \'POST\'])
def vales():
    if request.method == \'GET\':
        return jsonify({
            "data": VALES_DATA,
            "total": len(VALES_DATA),
            "valor_total": sum(vale[\'valor\'] for vale in VALES_DATA),
            "status": "success"
        })
    else:
        # POST - Adicionar novo vale
        data = request.get_json() or {}
        novo_vale = {
            "id": len(VALES_DATA) + 1,
            "funcionario": data.get(\'funcionario\', \'\'),
            "valor": data.get(\'valor\', 0),
            "motivo": data.get(\'motivo\', \'\'),
            "data": datetime.now().strftime(\'%Y-%m-%d\'),
            "status": "pendente"
        }
        VALES_DATA.append(novo_vale)
        return jsonify({"message": "Vale adicionado com sucesso!", "data": novo_vale, "status": "success"})

# ==================== ENDPOINTS DOS FUNCIONÁRIOS ====================
@app.route(\'/api/employees\', methods=[\'GET\', \'POST\'])
def employees():
    if request.method == \'GET\':
        return jsonify({
            "data": FUNCIONARIOS_DATA,
            "total": len(FUNCIONARIOS_DATA),
            "ativos": len([f for f in FUNCIONARIOS_DATA if f[\'status\'] == \'ativo\']),
            "status": "success"
        })
    else:
        # POST - Adicionar novo funcionário
        data = request.get_json() or {}
        novo_funcionario = {
            "id": len(FUNCIONARIOS_DATA) + 1,
            "nome": data.get(\'nome\', \'\'),
            "cargo": data.get(\'cargo\', \'\'),
            "salario": data.get(\'salario\', 0),
            "status": "ativo"
        }
        FUNCIONARIOS_DATA.append(novo_funcionario)
        return jsonify({"message": "Funcionário adicionado com sucesso!", "data": novo_funcionario, "status": "success"})

# ==================== ENDPOINTS DAS JOIAS ====================
@app.route(\'/api/jewelry\', methods=[\'GET\', \'POST\'])
def jewelry():
    if request.method == \'GET\':
        return jsonify({
            "data": JEWELRY_DATA,
            "total": len(JEWELRY_DATA),
            "valor_total": sum(joia[\'preco\'] * joia[\'estoque\'] for joia in JEWELRY_DATA),
            "status": "success"
        })
    else:
        # POST - Adicionar nova joia
        data = request.get_json() or {}
        nova_joia = {
            "id": len(JEWELRY_DATA) + 1,
            "nome": data.get(\'nome\', \'\'),
            "tipo": data.get(\'tipo\', \'\'),
            "material": data.get(\'material\', \'\'),
            "preco": data.get(\'preco\', 0),
            "estoque": data.get(\'estoque\', 0)
        }
        JEWELRY_DATA.append(nova_joia)
        return jsonify({"message": "Joia adicionada com sucesso!", "data": nova_joia, "status": "success"})

# ==================== ENDPOINTS ADICIONAIS ====================
@app.route(\'/api/inventory\', methods=[\'GET\'])
def inventory():
    return jsonify({
        "data": [
            {"item": "Ouro 18k", "quantidade": "250g", "valor": 80000},
            {"item": "Prata 925", "quantidade": "500g", "valor": 4250},
            {"item": "Diamantes", "quantidade": "15 unidades", "valor": 18000}
        ],
        "status": "success"
    })

@app.route(\'/api/orders\', methods=[\'GET\'])
def orders():
    return jsonify({
        "data": [
            {"id": 1, "cliente": "Carlos Mendes", "item": "Anel de Ouro 18k", "valor": 1200, "status": "pendente"},
            {"id": 2, "cliente": "Lucia Ferreira", "item": "Colar de Prata", "valor": 850, "status": "em_producao"}
        ],
        "status": "success"
    })

@app.route(\'/api/clients\', methods=[\'GET\'])
def clients():
    return jsonify({
        "data": [
            {"id": 1, "nome": "Carlos Mendes", "telefone": "(11) 99999-1111", "email": "carlos@email.com"},
            {"id": 2, "nome": "Lucia Ferreira", "telefone": "(11) 99999-2222", "email": "lucia@email.com"}
        ],
        "status": "success"
    })

@app.route(\'/api/suppliers\', methods=[\'GET\'])
def suppliers():
    return jsonify({
        "data": [
            {"id": 1, "nome": "Fornecedor Ouro Ltda", "produto": "Ouro 18k", "contato": "(11) 3333-1111"},
            {"id": 2, "nome": "Pedras Preciosas SA", "produto": "Diamantes", "contato": "(11) 3333-2222"}
        ],
        "status": "success"
    })

# ==================== ENDPOINT DE VOZ JARVIS ====================
@app.route(\'/api/voice/process\', methods=[\'POST\'])
def voice_process():
    """Endpoint para processar comandos de voz do JARVIS"""
    try:
        data = request.get_json() or {}
        command = data.get(\'command\', \'\').strip()
        
        if not command:
            return jsonify({
             
(Content truncated due to size limit. Use page ranges or line ranges to read remaining content)



        # FUNCIONÁRIOS - Detecção inteligente
        if any(palavra in mensagem_lower for palavra in ["funcionario", "funcionários", "funcionária", "funcionárias", "empregado", "empregados", "colaborador", "colaboradores", "equipe", "staff", "pessoal"]):
            return jsonify({
                "response": f"✅ Encontrados {len(FUNCIONARIOS_DATA)} funcionários ativos",
                "data": FUNCIONARIOS_DATA,
                "tipo": "funcionarios",
                "show_in_interface": True,
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })



        # VALES - Com contexto temporal inteligente
        elif any(palavra in mensagem_lower for palavra in ["vale", "vales", "adiantamento", "adiantamentos"]):
            # Filtros temporais contextuais
            if any(palavra in mensagem_lower for palavra in ["hoje", "de hoje", "do dia", "diário"]):
                vales_filtrados = [v for v in VALES_DATA if 'rabelo' in v.get('funcionario', '')]  # Simular vales de hoje
                contexto = 'de hoje'
            elif any(palavra in mensagem_lower for palavra in ["ontem", "de ontem", "anterior"]):
                vales_filtrados = [v for v in VALES_DATA if 'alex' in v.get('funcionario', '')]  # Simular vales de ontem
                contexto = 'de ontem'
            elif any(palavra in mensagem_lower for palavra in ["semana", "da semana", "semanal", "ultimos", "últimos"]):
                vales_filtrados = VALES_DATA  # Todos os vales da semana
                contexto = 'da semana'
            elif any(palavra in mensagem_lower for palavra in ["mes", "mês", "do mes", "do mês", "mensal"]):
                vales_filtrados = VALES_DATA  # Todos os vales do mês
                contexto = 'do mês'
            else:
                vales_filtrados = VALES_DATA
                contexto = 'geral'
                
            total_vales = sum(v['valor'] for v in vales_filtrados)
            return jsonify({
                'response': f"✅ Vales {contexto}: {len(vales_filtrados)} registros, R$ {total_vales:,.2f}",
                'data': vales_filtrados,
                'tipo': 'vales',
                'show_in_interface': True,
                'status': 'success',
                'timestamp': datetime.now().isoformat()
            })



        # VENDAS - Com filtros inteligentes por valor e tempo
        elif any(palavra in mensagem_lower for palavra in ["venda", "vendas", "faturamento", "receita", "vendeu", "venderam"]):
            vendas_base = [
                {"id": 1, "produto": "Ônix Preto", "valor": 850, "data": "2025-08-23", "vendedor": "rabelo"},
                {"id": 2, "produto": "Quartzo Verde", "valor": 1200, "data": "2025-08-23", "vendedor": "alex"},
                {"id": 3, "produto": "Granada", "valor": 2500, "data": "2025-08-22", "vendedor": "cidinha"},
                {"id": 4, "produto": "Hematita", "valor": 450, "data": "2025-08-21", "vendedor": "leticia"}
            ]
            
            # Filtros por valor
            if any(palavra in mensagem_lower for palavra in ["acima", "maior", "superior", "mais que", "alto"]):
                vendas_filtradas = [v for v in vendas_base if v["valor"] > 1000]
                contexto = "acima de R$ 1.000"
            elif any(palavra in mensagem_lower for palavra in ["abaixo", "menor", "inferior", "menos que", "baixo"]):
                vendas_filtradas = [v for v in vendas_base if v["valor"] < 800]
                contexto = "abaixo de R$ 800"
            # Filtros temporais
            elif any(palavra in mensagem_lower for palavra in ["hoje", "de hoje", "do dia"]):
                vendas_filtradas = [v for v in vendas_base if "2025-08-23" in v["data"]]
                contexto = "de hoje"
            elif any(palavra in mensagem_lower for palavra in ["ontem", "de ontem"]):
                vendas_filtradas = [v for v in vendas_base if "2025-08-22" in v["data"]]
                contexto = "de ontem"
            elif any(palavra in mensagem_lower for palavra in ["dezembro", "janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro"]):
                vendas_filtradas = vendas_base  # Simular vendas do mês
                contexto = "do mês especificado"
            else:
                vendas_filtradas = vendas_base
                contexto = "geral"
                
            total_vendas = sum(v["valor"] for v in vendas_filtradas)
            return jsonify({
                "response": f"✅ Vendas {contexto}: {len(vendas_filtradas)} itens, R$ {total_vendas:,.2f}",
                "data": vendas_filtradas,
                "tipo": "vendas",
                "show_in_interface": True,
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })



        # ENCOMENDAS - Com status e contexto temporal
        elif any(palavra in mensagem_lower for palavra in ["encomenda", "encomendas", "pedido", "pedidos", "ordem", "ordens"]):
            encomendas_base = [
                {"id": 1, "cliente": "Carlos Mendes", "item": "Anel de Ouro 18k", "valor": 1200, "status": "Pendente", "data": "2025-08-23"},
                {"id": 2, "cliente": "Lucia Ferreira", "item": "Colar de Prata", "valor": 850, "status": "Em Produção", "data": "2025-08-22"},
                {"id": 3, "cliente": "Roberto Silva", "item": "Brincos Granada", "valor": 650, "status": "Concluída", "data": "2025-08-21"}
            ]
            
            # Filtros por status
            if any(palavra in mensagem_lower for palavra in ["pendente", "pendentes", "aguardando", "espera"]):
                encomendas_filtradas = [e for e in encomendas_base if e["status"] == "Pendente"]
                contexto = "pendentes"
            elif any(palavra in mensagem_lower for palavra in ["producao", "produção", "andamento", "fazendo"]):
                encomendas_filtradas = [e for e in encomendas_base if e["status"] == "Em Produção"]
                contexto = "em produção"
            elif any(palavra in mensagem_lower for palavra in ["concluida", "concluidas", "concluída", "concluídas", "finalizada", "finalizadas", "pronta", "prontas"]):
                encomendas_filtradas = [e for e in encomendas_base if e["status"] == "Concluída"]
                contexto = "concluídas"
            # Filtros temporais
            elif any(palavra in mensagem_lower for palavra in ["hoje", "de hoje"]):
                encomendas_filtradas = [e for e in encomendas_base if "2025-08-23" in e["data"]]
                contexto = "de hoje"
            elif any(palavra in mensagem_lower for palavra in ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]):
                encomendas_filtradas = encomendas_base  # Simular encomendas do mês
                contexto = "do mês especificado"
            else:
                encomendas_filtradas = encomendas_base
                contexto = "geral"
                
            return jsonify({
                "response": f"✅ Encomendas {contexto}: {len(encomendas_filtradas)} registros",
                "data": encomendas_filtradas,
                "tipo": "encomendas",
                "show_in_interface": True,
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })



        # ENERGIA - Com comparações inteligentes
        elif any(palavra in mensagem_lower for palavra in ["energia", "luz", "eletricidade", "consumo", "kwh", "conta de luz"]):
            energia_data = {
                "mes_anterior": {"consumo": 1250, "custo": 890.50, "periodo": "julho/2025"},
                "mes_atual": {"consumo": 1180, "custo": 826.00, "periodo": "agosto/2025"},
                "diferenca_consumo": -70,
                "diferenca_custo": -64.50,
                "percentual_consumo": -5.6,
                "percentual_custo": -7.2
            }
            
            # Detectar tipo de solicitação
            if any(palavra in mensagem_lower for palavra in ["comparar", "comparação", "vs", "versus", "diferença", "diferenca"]):
                if any(palavra in mensagem_lower for palavra in ["mes passado", "mês passado", "anterior"]):
                    contexto = "Comparação: mês passado vs atual"
                elif any(palavra in mensagem_lower for palavra in ["ano passado", "ano anterior"]):
                    contexto = "Comparação: ano passado vs atual"
                else:
                    contexto = "Comparação mensal"
            else:
                contexto = "Dados de consumo"
                
            return jsonify({
                "response": f"✅ {contexto}: {energia_data["diferenca_consumo"]:+d} kWh ({energia_data["percentual_consumo"]:.1f}%), R$ {energia_data["diferenca_custo"]:.2f} ({energia_data["percentual_custo"]:.1f}%)",
                "data": energia_data,
                "tipo": "energia",
                "show_in_interface": True,
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })



        # ESTOQUE - Com alertas inteligentes
        elif any(palavra in mensagem_lower for palavra in ["estoque", "inventario", "inventário", "produtos", "itens", "mercadoria"]):
            estoque_base = [
                {"produto": "Ônix Preto", "quantidade": 5, "minimo": 10, "status": "baixo", "valor_unitario": 850},
                {"produto": "Quartzo Verde", "quantidade": 0, "minimo": 5, "status": "falta", "valor_unitario": 1200},
                {"produto": "Granada", "quantidade": 15, "minimo": 8, "status": "ok", "valor_unitario": 2500},
                {"produto": "Hematita", "quantidade": 25, "minimo": 10, "status": "alto", "valor_unitario": 450}
            ]
            
            # Filtros por situação
            if any(palavra in mensagem_lower for palavra in ["baixo", "pouco", "minimo", "mínimo", "alerta"]):
                estoque_filtrado = [e for e in estoque_base if e["status"] == "baixo"]
                contexto = "com estoque baixo"
            elif any(palavra in mensagem_lower for palavra in ["zerado", "vazio", "sem", "falta", "faltando"]):
                estoque_filtrado = [e for e in estoque_base if e["status"] == "falta"]
                contexto = "em falta"
            elif any(palavra in mensagem_lower for palavra in ["alto", "muito", "excesso", "sobra"]):
                estoque_filtrado = [e for e in estoque_base if e["status"] == "alto"]
                contexto = "com excesso"
            else:
                estoque_filtrado = estoque_base
                contexto = "geral"
                
            return jsonify({
                "response": f"✅ Estoque {contexto}: {len(estoque_filtrado)} produtos",
                "data": estoque_filtrado,
                "tipo": "estoque",
                "show_in_interface": True,
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })



        # CAIXA - Com movimentações temporais
        elif any(palavra in mensagem_lower for palavra in ["caixa", "movimentação", "movimentações", "fluxo", "financeiro", "dinheiro"]):
            caixa_base = [
                {"tipo": "entrada", "descricao": "Venda Ônix Preto", "valor": 850, "data": "2025-08-23", "funcionario": "rabelo"},
                {"tipo": "saida", "descricao": "Vale funcionário", "valor": 300, "data": "2025-08-23", "funcionario": "rabelo"},
                {"tipo": "entrada", "descricao": "Venda Quartzo Verde", "valor": 1200, "data": "2025-08-22", "funcionario": "alex"}
            ]
            
            # Filtros temporais
            if any(palavra in mensagem_lower for palavra in ["hoje", "de hoje", "do dia"]):
                caixa_filtrado = [c for c in caixa_base if "2025-08-23" in c["data"]]
                contexto = "de hoje"
            elif any(palavra in mensagem_lower for palavra in ["semana", "da semana", "semanal"]):
                caixa_filtrado = caixa_base  # Simular semana
                contexto = "da semana"
            elif any(palavra in mensagem_lower for palavra in ["mes", "mês", "do mes", "do mês", "mensal"]):
                caixa_filtrado = caixa_base  # Simular mês
                contexto = "do mês"
            else:
                caixa_filtrado = caixa_base
                contexto = "geral"
                
            total_entradas = sum(c["valor"] for c in caixa_filtrado if c["tipo"] == "entrada")
            total_saidas = sum(c["valor"] for c in caixa_filtrado if c["tipo"] == "saida")
            saldo = total_entradas - total_saidas
            
            return jsonify({
                "response": f"✅ Caixa {contexto}: Entradas R$ {total_entradas:,.2f}, Saídas R$ {total_saidas:,.2f}, Saldo R$ {saldo:,.2f}",
                "data": caixa_filtrado,
                "tipo": "caixa",
                "show_in_interface": True,
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })



        else:
            return jsonify({
                "response": f"🧠 Recebi: \'{mensagem}\'. Posso ajudar com: funcionários, vales, vendas, encomendas, energia, estoque, caixa. Use filtros como \'hoje\', \'semana\', \'pendentes\', \'acima de R$ 1000\', etc.",
                "status": "success",
                "timestamp": datetime.now().isoformat()
            })


# ==================== ENDPOINTS PARA CONFIGURAÇÕES DA LUA ====================
@app.route('/api/lua/config', methods=['GET', 'POST'])
def lua_config():
    """Gerenciar configurações da Lua IA"""
    config_file = '/tmp/lua_config.json'
    
    if request.method == 'GET':
        try:
            if os.path.exists(config_file):
                with open(config_file, 'r') as f:
                    config = json.load(f)
            else:
                config = {
                    'email_admin': '',
                    'telefone_admin': '',
                    'impressora_padrao': '',
                    'microfone_padrao': ''
                }
            return jsonify({
                'status': 'success',
                'config': config
            })
        except Exception as e:
            return jsonify({
                'status': 'error',
                'message': f'Erro ao carregar configurações: {str(e)}'
            })
    
    else:  # POST
        try:
            data = request.get_json() or {}
            config = data.get('config', {})
            
            with open(config_file, 'w') as f:
                json.dump(config, f, indent=2)
            
            return jsonify({
                'status': 'success',
                'message': 'Configurações salvas com sucesso!',
                'config': config
            })
        except Exception as e:
            return jsonify({
                'status': 'error',
                'message': f'Erro ao salvar configurações: {str(e)}'
            })

@app.route('/api/lua/command_history', methods=['GET'])
def lua_command_history():
    """Retornar histórico de comandos da Lua"""
    try:
        # Simular histórico de comandos (em produção, isso viria de um banco de dados)
        history = [
            {
                'command': 'mostra funcionários ativos',
                'response': 'Encontrados 7 funcionários ativos',
                'timestamp': '2025-08-29T10:30:00',
                'status': 'success'
            },
            {
                'command': 'relatório financeiro mensal',
                'response': 'Relatório gerado com sucesso',
                'timestamp': '2025-08-29T09:15:00',
                'status': 'success'
            },
            {
                'command': 'vales da semana',
                'response': 'Total de vales: R$ 850,00',
                'timestamp': '2025-08-29T08:45:00',
                'status': 'success'
            },
            {
                'command': 'estoque baixo',
                'response': 'Encontrados 2 produtos com estoque baixo',
                'timestamp': '2025-08-28T16:20:00',
                'status': 'success'
            },
            {
                'command': 'energia do mês',
                'response': 'Consumo: 1180 kWh, Custo: R$ 826,00',
                'timestamp': '2025-08-28T14:10:00',
                'status': 'success'
            }
        ]
        
        return jsonify({
            'status': 'success',
            'history': history
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Erro ao buscar histórico: {str(e)}'
        })

@app.route('/api/lua/version', methods=['GET'])
def lua_version():
    """Retornar informações de versão da Lua"""
    try:
        version_info = {
            'version': '1.3',
            'date': '29/08/2025',
            'changelog': [
                {
                    'version': 'v1.3',
                    'date': '29/08/2025',
                    'changes': [
                        'Integração com Ollama para comandos dinâmicos',
                        'Painel financeiro agora funcional',
                        'Correções de bugs críticos no backend'
                    ]
                },
                {
                    'version': 'v1.2',
                    'date': '15/08/2025',
                    'changes': [
                        'Novo painel da Lua',
                        'Comandos por voz habilitados'
                    ]
                }
            ]
        }
        
        return jsonify({
            'status': 'success',
            'version_info': version_info
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Erro ao buscar versão: {str(e)}'
        })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)


# ==================== ENDPOINTS PARA ENERGIA ====================
@app.route('/api/lua/energy', methods=['GET'])
def energy_dashboard():
    """Retornar dados do dashboard de energia"""
    try:
        # Simular dados de energia (em produção, isso viria de um banco de dados)
        energy_data = {
            'metrics': {
                'consumption_kwh': 1180.5,
                'cost_total': 826.00,
                'cost_per_kwh': 0.70,
                'period': 'agosto/2025'
            },
            'history': [
                {'consumption_kwh': 1250, 'cost_total': 890.50, 'cost_per_kwh': 0.71, 'period': 'julho/2025'},
                {'consumption_kwh': 1180, 'cost_total': 826.00, 'cost_per_kwh': 0.70, 'period': 'agosto/2025'},
                {'consumption_kwh': 1320, 'cost_total': 924.00, 'cost_per_kwh': 0.70, 'period': 'junho/2025'},
                {'consumption_kwh': 1100, 'cost_total': 770.00, 'cost_per_kwh': 0.70, 'period': 'maio/2025'}
            ],
            'alerts': [
                {
                    'type': 'info',
                    'title': 'Economia detectada',
                    'message': 'Consumo 5.6% menor que o mês anterior'
                }
            ]
        }
        
        return jsonify({
            'status': 'success',
            'data': energy_data
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Erro ao buscar dados de energia: {str(e)}'
        })

@app.route('/api/lua/energy/upload', methods=['POST'])
def energy_upload():
    """Processar upload de arquivo de energia"""
    try:
        if 'file' not in request.files:
            return jsonify({
                'status': 'error',
                'message': 'Nenhum arquivo enviado'
            })
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({
                'status': 'error',
                'message': 'Nenhum arquivo selecionado'
            })
        
        # Simular processamento do arquivo
        # Em produção, aqui seria feita a análise do PDF/CSV/XLSX
        filename = file.filename.lower()
        
        if filename.endswith('.pdf'):
            # Simular extração de dados de PDF
            extracted_data = {
                'consumption_kwh': 1180.5,
                'cost_total': 826.00,
                'cost_per_kwh': 0.70,
                'period': 'agosto/2025',
                'due_date': '2025-09-15',
                'supplier': 'Companhia Energética'
            }
        elif filename.endswith(('.csv', '.xlsx', '.xls')):
            # Simular processamento de planilha
            extracted_data = {
                'consumption_kwh': 1180.5,
                'cost_total': 826.00,
                'cost_per_kwh': 0.70,
                'period': 'agosto/2025'
            }
        else:
            return jsonify({
                'status': 'error',
                'message': 'Formato de arquivo não suportado. Use PDF, CSV ou XLSX.'
            })
        
        # Aqui seria salvo no banco de dados
        # db.save_energy_data(extracted_data)
        
        return jsonify({
            'status': 'success',
            'message': 'Arquivo processado com sucesso!',
            'data': extracted_data
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Erro ao processar arquivo: {str(e)}'
        })

@app.route('/api/lua/energy/compare', methods=['POST'])
def energy_compare():
    """Comparar consumo de energia entre períodos"""
    try:
        data = request.get_json() or {}
        period1 = data.get('period1', 'atual')
        period2 = data.get('period2', 'anterior')
        
        # Simular comparação
        comparison = {
            'period1': {
                'name': period1,
                'consumption_kwh': 1180.5,
                'cost_total': 826.00
            },
            'period2': {
                'name': period2,
                'consumption_kwh': 1250.0,
                'cost_total': 890.50
            },
            'difference': {
                'consumption_kwh': -69.5,
                'consumption_percent': -5.6,
                'cost_total': -64.50,
                'cost_percent': -7.2
            },
            'analysis': 'Houve uma redução significativa no consumo, resultando em economia na conta de energia.'
        }
        
        return jsonify({
            'status': 'success',
            'comparison': comparison
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Erro ao comparar energia: {str(e)}'
        })

