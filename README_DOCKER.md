# Guia de Deploy com Docker

Este guia explica como fazer o deploy da aplicação usando Docker.

## Pré-requisitos

- Docker instalado (versão 20.10 ou superior)
- Docker Compose instalado (versão 1.29 ou superior)

## Configuração Inicial

1. **Configure as variáveis de ambiente:**
   ```bash
   cp .env.example .env
   ```
   Edite o arquivo `.env` e adicione sua chave da API Groq:
   ```
   GROQ_API_KEY=sua_chave_aqui
   ```

## Deploy Local

### Opção 1: Usando Docker Compose (Recomendado)

```bash
# Build e iniciar os containers
docker-compose up -d

# Ver logs
docker-compose logs -f

# Parar os containers
docker-compose down

# Parar e remover volumes (cuidado: isso apaga o banco de dados)
docker-compose down -v
```

### Opção 2: Usando Docker diretamente

```bash
# Build da imagem
docker build -t agent_ia:latest .

# Executar o container
docker run -d \
  --name agent_ia \
  -p 8000:8000 \
  -e GROQ_API_KEY=sua_chave_aqui \
  -v $(pwd)/base:/app/base \
  -v $(pwd)/db:/app/db \
  agent_ia:latest

# Ver logs
docker logs -f agent_ia

# Parar o container
docker stop agent_ia

# Remover o container
docker rm agent_ia
```

## Acessar a Aplicação

Após iniciar os containers, acesse:
- **Aplicação**: http://localhost:8000
- **Documentação API**: http://localhost:8000/docs

## Deploy em Produção

### Opção 1: Deploy com Nginx (Recomendado para produção)

1. Descomente a seção do nginx no `docker-compose.yml`
2. Execute:
   ```bash
   docker-compose up -d
   ```
3. Acesse via http://seu-dominio.com

### Opção 2: Deploy em Cloud Providers

#### Railway
```bash
# Instale o Railway CLI
npm i -g @railway/cli

# Login
railway login

# Inicialize o projeto
railway init

# Deploy
railway up
```

#### Render
1. Conecte seu repositório GitHub ao Render
2. Selecione "Docker" como ambiente
3. Configure as variáveis de ambiente
4. Deploy automático!

#### Google Cloud Run
```bash
# Build e push para Google Container Registry
gcloud builds submit --tag gcr.io/[PROJECT-ID]/agent_ia

# Deploy
gcloud run deploy agent_ia \
  --image gcr.io/[PROJECT-ID]/agent_ia \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GROQ_API_KEY=sua_chave_aqui
```

#### AWS ECS/Fargate
```bash
# Build e push para ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin [ACCOUNT-ID].dkr.ecr.us-east-1.amazonaws.com
docker tag agent_ia:latest [ACCOUNT-ID].dkr.ecr.us-east-1.amazonaws.com/agent_ia:latest
docker push [ACCOUNT-ID].dkr.ecr.us-east-1.amazonaws.com/agent_ia:latest

# Crie um serviço ECS usando o console ou CLI
```

## Persistência de Dados

Os seguintes diretórios são persistidos via volumes:
- `./base` - Arquivos PDF enviados
- `./db` - Banco de dados vetorial Chroma

**Importante**: Faça backup regular desses diretórios!

## Troubleshooting

### Container não inicia
```bash
# Verifique os logs
docker-compose logs app

# Verifique se a porta 8000 está disponível
netstat -an | grep 8000
```

### Erro de permissão em volumes
```bash
# No Linux, ajuste as permissões
sudo chown -R $USER:$USER base db
```

### Rebuild após mudanças no código
```bash
# Rebuild a imagem
docker-compose build --no-cache

# Reinicie os containers
docker-compose up -d
```

### Limpar tudo e começar do zero
```bash
# Para e remove containers, redes e volumes
docker-compose down -v

# Remove a imagem
docker rmi agent_ia:latest

# Rebuild e inicie
docker-compose up -d --build
```

## Otimizações para Produção

1. **Use multi-stage builds** para reduzir o tamanho da imagem
2. **Configure limites de recursos** no docker-compose.yml:
   ```yaml
   deploy:
     resources:
       limits:
         cpus: '2'
         memory: 4G
       reservations:
         cpus: '1'
         memory: 2G
   ```
3. **Use secrets** para variáveis sensíveis em vez de .env
4. **Configure SSL/TLS** com Let's Encrypt no Nginx
5. **Implemente monitoramento** com Prometheus/Grafana

## Segurança

- Nunca commite o arquivo `.env` no Git
- Use secrets do Docker para dados sensíveis em produção
- Mantenha as imagens atualizadas: `docker-compose pull && docker-compose up -d`
- Configure firewall para expor apenas as portas necessárias

## Monitoramento

Para adicionar monitoramento básico:
```bash
# Ver uso de recursos
docker stats agent_ia_app

# Ver logs em tempo real
docker-compose logs -f --tail=100
```
