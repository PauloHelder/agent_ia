#!/bin/bash
# Script para fazer build e deploy local

set -e

echo "🚀 Iniciando build da aplicação..."

# Verificar se Docker está rodando
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker não está rodando. Por favor, inicie o Docker primeiro."
    exit 1
fi

# Verificar se .env existe
if [ ! -f .env ]; then
    echo "⚠️  Arquivo .env não encontrado. Copiando de .env.example..."
    cp .env.example .env
    echo "📝 Por favor, edite o arquivo .env com suas credenciais antes de continuar."
    exit 1
fi

# Build da imagem
echo "🔨 Building Docker image..."
docker-compose build

# Iniciar os containers
echo "🚀 Iniciando containers..."
docker-compose up -d

# Aguardar a aplicação ficar pronta
echo "⏳ Aguardando aplicação iniciar..."
sleep 10

# Verificar se está rodando
if docker-compose ps | grep -q "Up"; then
    echo "✅ Aplicação iniciada com sucesso!"
    echo "🌐 Acesse: http://localhost:8000"
    echo "📚 Documentação API: http://localhost:8000/docs"
    echo ""
    echo "Para ver os logs: docker-compose logs -f"
    echo "Para parar: docker-compose down"
else
    echo "❌ Erro ao iniciar a aplicação. Verifique os logs:"
    docker-compose logs
    exit 1
fi
