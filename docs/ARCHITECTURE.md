# 📐 Arquitetura dos Projetos

Este documento descreve a arquitetura técnica de cada projeto desenvolvido durante o semestre.

## 🏗️ Visão Geral da Arquitetura

```
unifacisa-2025-3/
├── blockchain-patient-registry/    # Sistema Descentralizado
├── cloud-cep-pipeline/            # Aplicação Web com CI/CD
├── contabilidade-pizzaria/         # Análise Financeira
└── docs/                          # Documentação Geral
```

## 🔗 1. Blockchain - Patient Registry

### Arquitetura Técnica
```
Frontend (HTML/JS/CSS)
    ↓
Web3.js (Biblioteca)
    ↓
Ethereum Provider (MetaMask/Ganache)
    ↓
Smart Contract (Solidity)
    ↓
Blockchain (Ganache Local)
```

### Componentes Principais

#### Smart Contract (`contracts/PatientRegistry.sol`)
- **Função**: Armazenamento descentralizado de dados de pacientes
- **Tecnologia**: Solidity
- **Recursos**: CRUD operations, eventos, modificadores de acesso

#### Frontend (`index.html`)
- **Função**: Interface de usuário
- **Tecnologia**: HTML5, CSS3, JavaScript vanilla
- **Integração**: Web3.js para comunicação com blockchain

#### Scripts de Deploy
- **`compile.js`**: Compilação dos contratos
- **`deploy.js`**: Deploy automatizado no Ganache

### Fluxo de Dados
1. Usuário interage com a interface web
2. Web3.js processa a requisição
3. Transação é enviada para o contrato
4. Dados são persistidos no blockchain
5. Eventos são emitidos e capturados pelo frontend

## ☁️ 2. Cloud - Pipeline CEP

### Arquitetura de Microsserviços
```
Cliente (Browser/API)
    ↓
Load Balancer (Docker)
    ↓
Flask Application
    ↓
Consulta CEP Module
    ↓
ViaCEP API Externa
```

### Componentes Principais

#### Aplicação Flask (`src/app.py`)
- **Função**: API REST para consulta de CEP
- **Tecnologia**: Python Flask
- **Endpoints**: 
  - `GET /cep/{cep}` - Consulta CEP
  - `GET /health` - Health check

#### Módulo de Consulta (`src/consulta_cep/`)
- **Função**: Lógica de negócio para consulta CEP
- **Tecnologia**: Python, requests
- **Recursos**: Validação, cache, tratamento de erros

#### Pipeline CI/CD (`.gitlab-ci.yml`)
```yaml
stages:
  - test        # Testes unitários
  - quality     # Análise de qualidade (flake8)
  - build       # Build da imagem Docker
  - deploy      # Deploy automatizado
```

#### Container Docker
- **Base Image**: Python 3.11-slim
- **Processo**: Multi-stage build
- **Otimizações**: Cache de layers, minimal dependencies

### Fluxo de CI/CD
1. **Commit** → Trigger pipeline
2. **Test Stage** → Executa testes unitários
3. **Quality Stage** → Análise de código com flake8
4. **Build Stage** → Constrói imagem Docker
5. **Deploy Stage** → Deploy no ambiente

## 📊 3. Contabilidade - Análise Financeira

### Arquitetura Documental
```
Análise de Negócios
    ↓
Modelagem Financeira
    ↓
Cálculo de Viabilidade
    ↓
Visualização de Dados
```

### Componentes

#### Análise Markdown (`Resumo_Custos_e_Pizzaria.md`)
- **Estrutura**: Modelo Canvas adaptado
- **Conteúdo**: Segmento, proposta de valor, custos
- **Métricas**: KPIs financeiros, projeções

#### Documentação Técnica (`Ponto de Equilíbrio (1).pdf`)
- **Cálculos**: Break-even point, ROI, payback
- **Gráficos**: Visualização de custos vs receita
- **Cenários**: Análise de diferentes situações

#### Diagramas Visuais (`Contabilidade.excalidraw`)
- **Fluxogramas**: Processos operacionais
- **Organogramas**: Estrutura organizacional
- **Canvas**: Modelo de negócios visual

## 🔄 Integração entre Projetos

### Conceitos Transversais
- **Versionamento**: Git para todos os projetos
- **Documentação**: Markdown padronizado
- **Qualidade**: Code review e boas práticas
- **Deploy**: Containerização com Docker

### Tecnologias Compartilhadas
- **Git**: Controle de versão
- **Docker**: Containerização
- **VS Code**: IDE de desenvolvimento
- **Markdown**: Documentação

## 🛡️ Segurança e Boas Práticas

### Blockchain
- ✅ Modificadores de acesso nos contratos
- ✅ Validação de inputs
- ✅ Tratamento de exceções
- ✅ Eventos para auditoria

### Cloud
- ✅ Validação de CEP
- ✅ Rate limiting
- ✅ Error handling
- ✅ Health checks
- ✅ Logs estruturados

### Geral
- ✅ Gitignore apropriado
- ✅ Secrets não commitados
- ✅ Documentação atualizada
- ✅ Testes automatizados

---
*Esta arquitetura demonstra a aplicação de diferentes paradigmas tecnológicos em um contexto acadêmico integrado.*