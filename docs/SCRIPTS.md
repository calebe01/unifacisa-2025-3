# 🛠️ Scripts de Desenvolvimento

Scripts úteis para desenvolvimento e manutenção dos projetos.

## 🚀 Scripts de Setup Rápido

### Setup Blockchain
```bash
cd blockchain-patient-registry
npm install
npm run compile
npm run deploy
npm run serve
```

### Setup Cloud
```bash
cd cloud-cep-pipeline
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
pip install -r requirements.txt
python src/app.py
```

### Setup com Docker
```bash
cd cloud-cep-pipeline
docker-compose up --build
```

## 🧪 Scripts de Teste

### Blockchain - Testes Manuais
```javascript
// Console do navegador (F12)
// Testar conexão com blockchain
if (typeof window.ethereum !== 'undefined') {
    console.log('MetaMask detectado!');
} else {
    console.log('MetaMask não encontrado');
}
```

### Cloud - Testes Automatizados
```bash
cd cloud-cep-pipeline
pytest tests/ -v --cov=src --cov-report=html
```

### Teste de API CEP
```bash
# Testar endpoint
curl http://localhost:5000/cep/01310-100

# Com Docker
curl http://localhost:5000/cep/01310-100
```

## 🔍 Scripts de Verificação

### Verificar Saúde dos Serviços
```bash
# API Health Check
curl http://localhost:5000/health

# Verificar Ganache
curl http://localhost:7545
```

### Lint e Qualidade de Código
```bash
# Python
cd cloud-cep-pipeline
flake8 src/ tests/

# JavaScript/Solidity
cd blockchain-patient-registry
npx solhint contracts/*.sol
```

## 📦 Scripts de Build e Deploy

### Build Docker Images
```bash
# Cloud project
cd cloud-cep-pipeline
docker build -t unifacisa-cep-api .

# Run container
docker run -p 5000:5000 unifacisa-cep-api
```

### Deploy Local Completo
```bash
#!/bin/bash
# deploy-all.sh

echo "🚀 Iniciando deploy completo dos projetos Unifacisa..."

# 1. Blockchain
echo "📗 Setup Blockchain Project..."
cd blockchain-patient-registry
npm install --silent
npm run compile
npm run deploy &
BLOCKCHAIN_PID=$!

# 2. Cloud
echo "☁️ Setup Cloud Project..."
cd ../cloud-cep-pipeline
docker-compose up --build -d

# 3. Aguardar serviços
echo "⏳ Aguardando serviços ficarem prontos..."
sleep 10

echo "✅ Deploy concluído!"
echo "🔗 Blockchain: http://localhost:8080"
echo "☁️ Cloud API: http://localhost:5000"
echo "📊 Contabilidade: Abra os arquivos na pasta contabilidade-pizzaria/"
```

### Cleanup
```bash
#!/bin/bash
# cleanup.sh

echo "🧹 Limpando ambiente de desenvolvimento..."

# Parar containers Docker
docker-compose -f cloud-cep-pipeline/docker-compose.yml down

# Limpar node_modules se necessário
# rm -rf blockchain-patient-registry/node_modules

# Limpar __pycache__
find . -type d -name "__pycache__" -exec rm -rf {} +

# Limpar arquivos temporários
find . -name "*.pyc" -delete
find . -name "*.log" -delete

echo "✅ Limpeza concluída!"
```

## 🚨 Troubleshooting Scripts

### Resetar Blockchain
```bash
cd blockchain-patient-registry
rm -rf build/
npm run compile
npm run deploy
```

### Resetar Ambiente Python
```bash
cd cloud-cep-pipeline
deactivate  # se venv ativo
rm -rf venv/
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Verificar Portas em Uso
```bash
# Windows
netstat -ano | findstr :8080
netstat -ano | findstr :5000
netstat -ano | findstr :7545

# Linux/Mac
lsof -i :8080
lsof -i :5000
lsof -i :7545
```

## 📋 Checklist de Deploy

- [ ] Node.js instalado (v14+)
- [ ] Python instalado (v3.8+)  
- [ ] Docker instalado e rodando
- [ ] Ganache configurado na porta 7545
- [ ] MetaMask instalado no navegador
- [ ] Portas 5000, 7545, 8080 disponíveis
- [ ] Dependências instaladas
- [ ] Testes passando
- [ ] Contratos compilados e deployed

---
*Execute estes scripts na ordem para um setup rápido e confiável dos projetos.*