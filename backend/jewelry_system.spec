# -*- mode: python ; coding: utf-8 -*-

import os
from pathlib import Path

block_cipher = None

# Diretório base
base_dir = os.path.dirname(os.path.abspath(SPEC))
src_dir = os.path.join(base_dir, 'src')

# Coletar todos os arquivos Python do src
python_files = []
for root, dirs, files in os.walk(src_dir):
    for file in files:
        if file.endswith('.py'):
            python_files.append(os.path.join(root, file))

# Dados adicionais (imagens, banco de dados, etc.)
datas = [
    (os.path.join(src_dir, 'static'), 'src/static'),
    (os.path.join(src_dir, 'database'), 'src/database'),
]

# Imports ocultos necessários
hiddenimports = [
    'flask',
    'flask_cors',
    'flask_sqlalchemy',
    'sqlalchemy',
    'sqlalchemy.ext.declarative',
    'sqlalchemy.orm',
    'pandas',
    'numpy',
    'werkzeug',
    'jinja2',
    'markupsafe',
    'itsdangerous',
    'click',
    'blinker',
]

a = Analysis(
    ['main_standalone.py'],
    pathex=[base_dir, src_dir],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='JewelrySystem',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,
)

