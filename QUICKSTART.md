# 🚀 Guia Rápido de Deploy com Docker

## ⚡ Início Rápido (Windows)

1. **Configure as variáveis de ambiente:**
   ```powershell
   # Se o arquivo .env não existir, copie do exemplo
   Copy-Item .env.example .env
   # Edite e adicione sua GROQ_API_KEY
   notepad .env
   ```

2. **Execute o script de deploy:**
   ```powershell
   .\deploy.ps1
   ```

3. **Acesse a aplicação:**
   - Frontend: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## 🐧 Início Rápido (Linux/Mac)

1. **Configure as variáveis de ambiente:**
   ```bash
   cp .env.example .env
   nano .env  # ou use seu editor preferido
   ```

2. **Execute o script de deploy:**
   ```bash
   chmod +x deploy.sh
   ./deploy.sh
   ```

## 📋 Comandos Úteis

### Ver logs em tempo real
```powershell
docker-compose logs -f
```

### Parar a aplicação
```powershell
docker-compose down
```

### Reiniciar após mudanças no código
```powershell
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Acessar o shell do container
```powershell
docker-compose exec app bash
```

### Ver status dos containers
```powershell
docker-compose ps
```

### Limpar tudo (CUIDADO: apaga o banco de dados)
```powershell
docker-compose down -v
```

## 🌐 Deploy em Produção

### Railway (Recomendado - Mais Fácil)

1. Instale o Railway CLI:
   ```powershell
   npm install -g @railway/cli
   ```

2. Faça login:
   ```powershell
   railway login
   ```

3. Inicialize e faça deploy:
   ```powershell
   railway init
   railway up
   ```

4. Configure a variável de ambiente no dashboard:
   - Vá para o dashboard do Railway
   - Adicione `GROQ_API_KEY` nas variáveis de ambiente

### Render

1. Conecte seu repositório GitHub ao Render
2. Crie um novo "Web Service"
3. Selecione "Docker" como ambiente
4. Configure a variável `GROQ_API_KEY`
5. Deploy automático!

### Google Cloud Run

```powershell
# Autentique-se
gcloud auth login

# Configure o projeto
gcloud config set project SEU-PROJECT-ID

# Build e deploy
gcloud run deploy agent-ia `
  --source . `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --set-env-vars GROQ_API_KEY=sua_chave_aqui
```

## 🔧 Troubleshooting

### Porta 8000 já está em uso
```powershell
# Encontre o processo usando a porta
netstat -ano | findstr :8000

# Mate o processo (substitua PID pelo número encontrado)
taskkill /PID <PID> /F

# Ou mude a porta no docker-compose.yml
# ports:
#   - "8001:8000"  # Usa porta 8001 no host
```

### Container não inicia
```powershell
# Veja os logs detalhados
docker-compose logs app

# Verifique se o Docker Desktop está rodando
docker info
```

### Erro de permissão (Linux)
```bash
sudo chown -R $USER:$USER base db
```

### Rebuild completo
```powershell
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

## 📊 Monitoramento

### Ver uso de recursos
```powershell
docker stats agent_ia_app
```

### Health check manual
```powershell
curl http://localhost:8000/
```

## 🔒 Segurança

- ✅ Nunca commite o arquivo `.env`
- ✅ Use secrets em produção
- ✅ Mantenha as dependências atualizadas
- ✅ Configure HTTPS em produção (use Nginx ou o proxy do cloud provider)

## 📦 Estrutura de Volumes

- `./base` - Arquivos PDF enviados (persistente)
- `./db` - Banco de dados vetorial Chroma (persistente)

**Importante:** Faça backup regular desses diretórios!
