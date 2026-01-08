# PowerShell script para fazer build e deploy local no Windows

Write-Host "🚀 Iniciando build da aplicação..." -ForegroundColor Green

# Verificar se Docker está rodando
try {
    docker info | Out-Null
} catch {
    Write-Host "❌ Docker não está rodando. Por favor, inicie o Docker Desktop primeiro." -ForegroundColor Red
    exit 1
}

# Verificar se .env existe
if (-not (Test-Path .env)) {
    Write-Host "⚠️  Arquivo .env não encontrado. Copiando de .env.example..." -ForegroundColor Yellow
    Copy-Item .env.example .env
    Write-Host "📝 Por favor, edite o arquivo .env com suas credenciais antes de continuar." -ForegroundColor Yellow
    Write-Host "Pressione qualquer tecla para abrir o arquivo .env..."
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    notepad .env
    exit 1
}

# Build da imagem
Write-Host "🔨 Building Docker image..." -ForegroundColor Cyan
docker-compose build

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Erro ao fazer build da imagem" -ForegroundColor Red
    exit 1
}

# Iniciar os containers
Write-Host "🚀 Iniciando containers..." -ForegroundColor Cyan
docker-compose up -d

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Erro ao iniciar containers" -ForegroundColor Red
    exit 1
}

# Aguardar a aplicação ficar pronta
Write-Host "⏳ Aguardando aplicação iniciar..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

# Verificar se está rodando
$status = docker-compose ps
if ($status -match "Up") {
    Write-Host "✅ Aplicação iniciada com sucesso!" -ForegroundColor Green
    Write-Host "🌐 Acesse: http://localhost:8000" -ForegroundColor Cyan
    Write-Host "📚 Documentação API: http://localhost:8000/docs" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Para ver os logs: docker-compose logs -f" -ForegroundColor Yellow
    Write-Host "Para parar: docker-compose down" -ForegroundColor Yellow
    
    # Abrir o navegador
    Start-Process "http://localhost:8000"
} else {
    Write-Host "❌ Erro ao iniciar a aplicação. Verifique os logs:" -ForegroundColor Red
    docker-compose logs
    exit 1
}
