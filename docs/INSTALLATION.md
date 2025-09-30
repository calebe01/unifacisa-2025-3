# 🚀 Guia de Instalação e Execução dos Projetos

Este documento fornece instruções detalhadas para executar todos os projetos do repositório.

## 📋 Pré-requisitos

### Ferramentas Necessárias

- **Node.js** (v14+) - Para o projeto Blockchain
- **Python** (v3.8+) - Para o projeto Cloud
- **Docker** - Para containerização
- **Git** - Controle de versão
- **Ganache** - Blockchain local (para Blockchain)

## 🔗 1. Projeto Blockchain - Patient Registry

### Instalação

```bash
cd blockchain-patient-registry
npm install
```

### Configuração
1. Abra o **Ganache** na porta 7545
2. Certifique-se de que há contas com ETH disponível

### Execução
```bash
# Compilar contratos
npm run compile

# Deploy dos contratos
npm run deploy

# Iniciar servidor web
npm run serve
```

**Acesso**: http://localhost:8080

### Scripts Disponíveis
- `npm run compile` - Compila os contratos Solidity
- `npm run deploy` - Faz deploy dos contratos no Ganache
- `npm run serve` - Inicia o servidor web local

## ☁️ 2. Projeto Cloud - Pipeline CEP

### Instalação

```bash
cd cloud-cep-pipeline

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente (Windows)
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### Execução Local
```bash
# Executar aplicação
python src/app.py
```

### Execução com Docker
```bash
# Construir imagem
docker build -t consulta-cep .

# Executar container
docker run -p 5000:5000 consulta-cep
```

### Execução com Docker Compose
```bash
docker-compose up
```

### Testes
```bash
# Executar testes unitários
python -m pytest tests/ -v

# Executar com cobertura
python -m pytest tests/ --cov=src --cov-report=html
```

## 📊 3. Projeto Contabilidade - Análise Pizzaria

### Visualização dos Arquivos

#### Arquivo Excalidraw
1. Acesse [excalidraw.com](https://excalidraw.com)
2. Use "File > Open" e selecione `Contabilidade.excalidraw`
3. Ou arraste o arquivo para o navegador

#### Documentos PDF
- Use qualquer visualizador de PDF
- Recomendado: Adobe Reader, Browser PDF viewer

#### Markdown
- Visualize diretamente no GitHub
- Ou use qualquer editor Markdown (VS Code, Typora)

## 🛠️ Solução de Problemas

### Blockchain
- **Erro de conexão**: Verifique se o Ganache está rodando na porta 7545
- **Erro de gas**: Ajuste o gas limit nas transações
- **Contrato não encontrado**: Execute `npm run deploy` novamente

### Cloud
- **Erro de importação**: Verifique se o ambiente virtual está ativo
- **Porta ocupada**: Mude a porta no arquivo `app.py`
- **Erro de dependências**: Execute `pip install -r requirements.txt`

### Docker
- **Erro de build**: Verifique se o Docker está rodando
- **Porta ocupada**: Mude a porta no `docker-compose.yml`

## 📚 Links Úteis

- [Documentação Solidity](https://docs.soliditylang.org/)
- [Web3.js Documentation](https://web3js.readthedocs.io/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Excalidraw](https://excalidraw.com/)

---
*Para dúvidas ou problemas, consulte a documentação específica de cada projeto.*