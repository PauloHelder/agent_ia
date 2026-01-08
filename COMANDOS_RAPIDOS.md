# 🚀 Comandos Rápidos - Docker Deploy

## 🏃 Início Rápido

### Primeira vez (Windows)
```powershell
# 1. Configure o ambiente
Copy-Item .env.example .env
notepad .env  # Adicione sua GROQ_API_KEY

# 2. Execute o deploy
.\deploy.ps1
```

### Primeira vez (Linux/Mac)
```bash
# 1. Configure o ambiente
cp .env.example .env
nano .env  # Adicione sua GROQ_API_KEY

# 2. Execute o deploy
chmod +x deploy.sh
./deploy.sh
```

---

## 🐳 Docker Compose

```powershell
# Iniciar (modo detached)
docker-compose up -d

# Iniciar e ver logs
docker-compose up

# Parar
docker-compose down

# Parar e remover volumes (CUIDADO!)
docker-compose down -v

# Ver logs em tempo real
docker-compose logs -f

# Ver logs de um serviço específico
docker-compose logs -f app

# Ver status
docker-compose ps

# Rebuild sem cache
docker-compose build --no-cache

# Rebuild e reiniciar
docker-compose up -d --build

# Executar comando no container
docker-compose exec app bash

# Ver uso de recursos
docker stats
```

---

## 🔨 Docker Direto

```powershell
# Build da imagem
docker build -t agent_ia:latest .

# Build sem cache
docker build --no-cache -t agent_ia:latest .

# Build com Dockerfile específico
docker build -f Dockerfile.production -t agent_ia:prod .

# Executar container
docker run -d -p 8000:8000 --name agent_ia --env-file .env agent_ia:latest

# Executar com volumes
docker run -d -p 8000:8000 `
  --name agent_ia `
  --env-file .env `
  -v ${PWD}/base:/app/base `
  -v ${PWD}/db:/app/db `
  agent_ia:latest

# Ver logs
docker logs -f agent_ia

# Parar container
docker stop agent_ia

# Iniciar container parado
docker start agent_ia

# Remover container
docker rm agent_ia

# Remover container forçado
docker rm -f agent_ia

# Acessar shell do container
docker exec -it agent_ia bash

# Ver processos no container
docker top agent_ia

# Inspecionar container
docker inspect agent_ia

# Ver uso de recursos
docker stats agent_ia
```

---

## 🧹 Limpeza

```powershell
# Remover containers parados
docker container prune

# Remover imagens não usadas
docker image prune

# Remover volumes não usados
docker volume prune

# Remover networks não usadas
docker network prune

# Limpar tudo (CUIDADO!)
docker system prune -a

# Limpar tudo incluindo volumes (MUITO CUIDADO!)
docker system prune -a --volumes

# Ver espaço usado pelo Docker
docker system df
```

---

## 🔍 Debug e Troubleshooting

```powershell
# Ver logs detalhados
docker-compose logs -f --tail=100

# Verificar health check
curl http://localhost:8000/

# Verificar se a porta está em uso (Windows)
netstat -ano | findstr :8000

# Matar processo na porta (Windows)
taskkill /PID <PID> /F

# Verificar se a porta está em uso (Linux/Mac)
lsof -i :8000

# Matar processo na porta (Linux/Mac)
kill -9 <PID>

# Rebuild completo
docker-compose down -v
docker system prune -a
docker-compose build --no-cache
docker-compose up -d

# Ver variáveis de ambiente no container
docker-compose exec app env

# Testar conexão com o container
docker-compose exec app curl http://localhost:8000/

# Ver arquivos no container
docker-compose exec app ls -la /app/
```

---

## ☁️ Deploy em Cloud

### Railway
```powershell
# Instalar CLI
npm install -g @railway/cli

# Login
railway login

# Inicializar projeto
railway init

# Deploy
railway up

# Ver logs
railway logs

# Abrir dashboard
railway open
```

### Render
```powershell
# Render usa Git, então apenas:
git add .
git commit -m "Deploy to Render"
git push origin main
# Deploy automático acontece!
```

### Google Cloud Run
```powershell
# Login
gcloud auth login

# Configurar projeto
gcloud config set project SEU-PROJECT-ID

# Deploy
gcloud run deploy agent-ia `
  --source . `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --set-env-vars GROQ_API_KEY=sua_chave

# Ver logs
gcloud run services logs read agent-ia

# Deletar serviço
gcloud run services delete agent-ia
```

### Docker Hub (para compartilhar imagem)
```powershell
# Login
docker login

# Tag da imagem
docker tag agent_ia:latest seu-usuario/agent_ia:latest

# Push para Docker Hub
docker push seu-usuario/agent_ia:latest

# Pull da imagem
docker pull seu-usuario/agent_ia:latest
```

---

## 📊 Monitoramento

```powershell
# Ver uso de recursos em tempo real
docker stats

# Ver uso de recursos de um container específico
docker stats agent_ia_app

# Ver processos rodando
docker-compose top

# Health check manual
curl http://localhost:8000/
curl http://localhost:8000/docs

# Testar endpoint de chat
curl -X POST http://localhost:8000/chat `
  -H "Content-Type: application/json" `
  -d '{"texto":"Olá"}'

# Testar upload (Windows PowerShell)
$file = Get-Item "caminho/para/arquivo.pdf"
Invoke-RestMethod -Uri http://localhost:8000/upload `
  -Method Post `
  -Form @{file=$file}

# Listar arquivos
curl http://localhost:8000/files
```

---

## 🔄 Backup e Restore

```powershell
# Backup dos volumes
docker run --rm `
  -v agent_ia_base:/data/base `
  -v agent_ia_db:/data/db `
  -v ${PWD}:/backup `
  ubuntu tar czf /backup/backup-$(Get-Date -Format "yyyy-MM-dd").tar.gz /data

# Restore dos volumes
docker run --rm `
  -v agent_ia_base:/data/base `
  -v agent_ia_db:/data/db `
  -v ${PWD}:/backup `
  ubuntu tar xzf /backup/backup-2026-01-08.tar.gz -C /

# Backup manual (copiar diretórios)
Copy-Item -Recurse base backup/base-$(Get-Date -Format "yyyy-MM-dd")
Copy-Item -Recurse db backup/db-$(Get-Date -Format "yyyy-MM-dd")
```

---

## 🎯 Comandos Mais Usados

```powershell
# Desenvolvimento diário
docker-compose up -d              # Iniciar
docker-compose logs -f            # Ver logs
docker-compose down               # Parar

# Após mudanças no código
docker-compose build              # Rebuild
docker-compose up -d              # Reiniciar

# Problemas? Reset completo
docker-compose down -v            # Parar e limpar
docker-compose build --no-cache   # Rebuild do zero
docker-compose up -d              # Iniciar

# Ver o que está acontecendo
docker-compose ps                 # Status
docker-compose logs -f --tail=50  # Últimos 50 logs
docker stats                      # Uso de recursos
```

---

## 📱 URLs Importantes

- **Aplicação Local**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Redoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/

---

## 💡 Dicas

1. **Sempre use `-d`** para rodar em background
2. **Use `--no-cache`** quando tiver problemas estranhos
3. **Faça backup** antes de `docker-compose down -v`
4. **Monitore recursos** com `docker stats`
5. **Veja os logs** quando algo der errado
6. **Use `.env`** para variáveis sensíveis
7. **Nunca commite** o arquivo `.env`

---

**Última atualização:** 2026-01-08
