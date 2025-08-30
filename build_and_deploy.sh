#!/bin/bash

# Script para buildar o frontend e integrar com o Flask

echo "🚀 Iniciando build e deploy do Sistema Rabelo..."
echo "================================================"

# Verificar se estamos no diretório correto
if [ ! -d "frontend" ] || [ ! -d "backend" ]; then
    echo "❌ Erro: Execute este script no diretório raiz do projeto"
    exit 1
fi

# Navegar para o diretório do frontend
cd frontend

echo "📦 Instalando dependências do frontend..."
npm install

if [ $? -ne 0 ]; then
    echo "❌ Erro ao instalar dependências do frontend"
    exit 1
fi

echo "🔨 Buildando o frontend..."
npm run build

if [ $? -ne 0 ]; then
    echo "❌ Erro ao buildar o frontend"
    exit 1
fi

# Voltar para o diretório raiz
cd ..

echo "📁 Criando diretório static no backend..."
mkdir -p backend/src/static

echo "📋 Copiando arquivos do build para o backend..."
cp -r frontend/dist/* backend/src/static/

if [ $? -eq 0 ]; then
    echo "✅ Frontend buildado e copiado com sucesso!"
    echo "📍 Arquivos copiados para: backend/src/static/"
    echo ""
    echo "🎯 Para executar o sistema:"
    echo "   cd backend"
    echo "   pip install -r requirements.txt"
    echo "   python run.py"
    echo ""
    echo "🌐 O sistema estará disponível em: http://localhost:5000"
else
    echo "❌ Erro ao copiar arquivos do frontend"
    exit 1
fi

echo "================================================"
echo "✅ Build e deploy concluídos com sucesso!"

