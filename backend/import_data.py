#!/usr/bin/env python3
"""
Script para importar dados dos CSVs para a base de dados SQLite
"""
import os
import sys
import pandas as pd
from pathlib import Path

# Adicionar o diretório do projeto ao path
sys.path.insert(0, os.path.dirname(__file__))

from src.main import app
from src.models.user import db
from src.models.jewelry import Jewelry
from src.models.material import Material
from src.models.pattern import Pattern
from src.models.stone import Stone

def clean_value(value):
    """Limpar valores NaN e converter para None"""
    if pd.isna(value):
        return None
    if isinstance(value, str) and value.strip() == '':
        return None
    return value

def import_patterns():
    """Importar padrões"""
    print("Importando padrões...")
    csv_path = Path('../upload/padroes.csv')
    
    if not csv_path.exists():
        print(f"Arquivo {csv_path} não encontrado!")
        return
    
    df = pd.read_csv(csv_path, encoding='latin-1', on_bad_lines='skip')
    
    count = 0
    for _, row in df.iterrows():
        try:
            pattern = Pattern(
                idpa=int(row['idpa']) if pd.notna(row['idpa']) else None,
                idpaimp=clean_value(row['idpaimp']),
                foto=clean_value(row['foto']),
                tipo=clean_value(row['tipo']),
                code=clean_value(row['code']),
                colecao=clean_value(row['colecao']),
                nome=clean_value(row['nome']),
                tempo=clean_value(row['tempo']) or 0.0,
                noticia=clean_value(row['noticia']),
                comp=clean_value(row['comp']) or 0.0,
                lag=clean_value(row['lag']) or 0.0,
                alt=clean_value(row['alt']) or 0.0
            )
            
            # Verificar se já existe
            existing = Pattern.query.filter_by(idpa=pattern.idpa).first()
            if not existing:
                db.session.add(pattern)
                count += 1
                
        except Exception as e:
            print(f"Erro ao importar padrão {row.get('idpa', 'N/A')}: {e}")
            continue
    
    db.session.commit()
    print(f"Importados {count} padrões")

def import_materials():
    """Importar materiais"""
    print("Importando materiais...")
    csv_path = Path('../upload/material.csv')
    
    if not csv_path.exists():
        print(f"Arquivo {csv_path} não encontrado!")
        return
    
    df = pd.read_csv(csv_path, encoding='latin-1', on_bad_lines='skip')
    
    count = 0
    for _, row in df.iterrows():
        try:
            material = Material(
                idmat=int(row['idmat']) if pd.notna(row['idmat']) else None,
                idmatimp=clean_value(row['idmatimp']),
                foto=clean_value(row['foto']),
                tipo=clean_value(row['tipo']),
                nome=clean_value(row['nome']),
                dimensao=clean_value(row['dimensao']),
                precopordimensao=clean_value(row['precopordimensao']) or 0.0,
                cor=clean_value(row['cor']),
                noticia=clean_value(row['noticia']),
                ststoque=clean_value(row['ststoque']),
                qmin=int(clean_value(row['qmin']) or 0),
                webexport=bool(clean_value(row['webexport']) or 0),
                exportiert=clean_value(row['exportiert'])
            )
            
            # Verificar se já existe
            existing = Material.query.filter_by(idmat=material.idmat).first()
            if not existing:
                db.session.add(material)
                count += 1
                
        except Exception as e:
            print(f"Erro ao importar material {row.get('idmat', 'N/A')}: {e}")
            continue
    
    db.session.commit()
    print(f"Importados {count} materiais")

def import_stones():
    """Importar pedras"""
    print("Importando pedras...")
    csv_path = Path('../upload/pedras.csv')
    
    if not csv_path.exists():
        print(f"Arquivo {csv_path} não encontrado!")
        return
    
    df = pd.read_csv(csv_path, encoding='latin-1', on_bad_lines='skip')
    
    count = 0
    for _, row in df.iterrows():
        try:
            stone = Stone(
                idpe=int(row['idpe']) if pd.notna(row['idpe']) else None,
                idpeimp=clean_value(row['idpeimp']),
                foto=clean_value(row['foto']),
                tipo=clean_value(row['tipo']),
                lapidacao=clean_value(row['lapidacao']),
                material=clean_value(row['material']),
                cor=clean_value(row['cor']),
                comprimento=clean_value(row['comprimento']) or 0.0,
                largura=clean_value(row['largura']) or 0.0,
                altura=clean_value(row['altura']) or 0.0,
                peso=clean_value(row['peso']) or 0.0,
                tempo=clean_value(row['tempo']) or 0.0,
                preco=clean_value(row['preco']) or 0.0,
                noticia=clean_value(row['noticia']),
                ststoque=clean_value(row['ststoque']),
                qmin=clean_value(row['qmin']) or 0.0,
                nasjoias=bool(clean_value(row['nasjoias']) or 0),
                webexport=bool(clean_value(row['webexport']) or 0),
                exportiert=clean_value(row['exportiert'])
            )
            
            # Verificar se já existe
            existing = Stone.query.filter_by(idpe=stone.idpe).first()
            if not existing:
                db.session.add(stone)
                count += 1
                
        except Exception as e:
            print(f"Erro ao importar pedra {row.get('idpe', 'N/A')}: {e}")
            continue
    
    db.session.commit()
    print(f"Importadas {count} pedras")

def import_jewelry():
    """Importar joias"""
    print("Importando joias...")
    csv_path = Path('../upload/joias.csv')
    
    if not csv_path.exists():
        print(f"Arquivo {csv_path} não encontrado!")
        return
    
    df = pd.read_csv(csv_path, encoding='latin-1', on_bad_lines='skip')
    
    count = 0
    for _, row in df.iterrows():
        try:
            # Encontrar o padrão correspondente
            pattern_id = None
            if pd.notna(row['idpa']):
                pattern = Pattern.query.filter_by(idpa=int(row['idpa'])).first()
                if pattern:
                    pattern_id = pattern.id
            
            jewelry = Jewelry(
                idj=int(row['idj']) if pd.notna(row['idj']) else None,
                idjimp=clean_value(row['idjimp']),
                idpa=pattern_id,  # Usar o ID interno, não o idpa original
                foto=clean_value(row['foto']),
                noticia=clean_value(row['noticia']),
                descricao=clean_value(row['descricao']),
                escondido=bool(clean_value(row['escondido']) or 0),
                precomat=clean_value(row['precomat']) or 0.0,
                precoped=clean_value(row['precoped']) or 0.0,
                precotem=clean_value(row['precotem']) or 0.0,
                preco0=clean_value(row['preco0']) or 0.0,
                preco1=clean_value(row['preco1']) or 0.0,
                preco2=clean_value(row['preco2']) or 0.0,
                lucro1=clean_value(row['lucro1']) or 1.0,
                lucro2=clean_value(row['lucro2']) or 1.2,
                qmin=clean_value(row['qmin']) or 0.0,
                precoweb=clean_value(row['precoweb']),
                webexport=bool(clean_value(row['webexport']) or 0),
                exportiert=clean_value(row['exportiert'])
            )
            
            # Verificar se já existe
            existing = Jewelry.query.filter_by(idj=jewelry.idj).first()
            if not existing:
                db.session.add(jewelry)
                count += 1
                
        except Exception as e:
            print(f"Erro ao importar joia {row.get('idj', 'N/A')}: {e}")
            continue
    
    db.session.commit()
    print(f"Importadas {count} joias")

def main():
    """Função principal"""
    print("Iniciando importação de dados...")
    
    with app.app_context():
        # Importar na ordem correta (padrões primeiro, depois joias)
        import_patterns()
        import_materials()
        import_stones()
        import_jewelry()
    
    print("Importação concluída!")

if __name__ == '__main__':
    main()

