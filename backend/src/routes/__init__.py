"""
Módulo de rotas - Exporta todos os blueprints disponíveis
"""

# Importar todos os blueprints disponíveis
from .user import user_bp
from .jewelry import jewelry_bp
from .materials import materials_bp
from .patterns import patterns_bp
from .patterns_enhanced import patterns_enhanced_bp
from .stones import stones_bp
from .dashboard import dashboard_bp
from .employees import employees_bp
from .vales import vales_bp
from .payments import payments_bp
from .payroll import payroll_bp
from .caixa import caixa_bp
from .orders import orders_bp
from .inventory import inventory_bp
from .costs import costs_bp
from .notas import notas_bp
from .financial import financial_bp
from .lua_dashboard import lua_dashboard_bp

# Lista de todos os blueprints para facilitar importação
__all__ = [
    'user_bp',
    'jewelry_bp', 
    'materials_bp',
    'patterns_bp',
    'patterns_enhanced_bp',
    'stones_bp',
    'dashboard_bp',
    'employees_bp',
    'vales_bp',
    'payments_bp',
    'payroll_bp',
    'caixa_bp',
    'orders_bp',
    'inventory_bp',
    'costs_bp',
    'notas_bp',
    'financial_bp',
    'lua_dashboard_bp'
]

