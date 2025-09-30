# GUIA DE APRESENTAÇÃO - Sistema de Cadastro de Pacientes Blockchain

## SUMÁRIO EXECUTIVO

**Projeto**: Sistema descentralizado para cadastro de pacientes usando Ethereum/Solidity  
**Tecnologias**: Solidity, Web3.js, HTML/CSS/JavaScript, Ganache  
**Objetivo**: Demonstrar aplicação prática de blockchain na área da saúde  

---

## PASSO A PASSO PARA APRESENTAÇÃO

### **ETAPA 1: PREPARAÇÃO DO AMBIENTE (5 minutos)**

#### 1.1 - Verificar se o Ganache está rodando
```bash
# O Ganache deve estar:
# ✅ Aberto na porta 7545 (padrão)
# ✅ Com contas disponíveis (ETH para transações)
# ✅ Network ID visível
```

#### 1.2 - Abrir o terminal no diretório do projeto
```bash
cd "c:\Users\calee\OneDrive\Área de Trabalho\Excalidraws\Blockchain\FASE 2\patient-registry"
```

#### 1.3 - Verificar se as dependências estão instaladas
```bash
npm install
```

---

### **ETAPA 2: COMPILAÇÃO E DEPLOY (10 minutos)**

#### 2.1 - Compilar o Contrato Inteligente
```bash
npm run compile
```

**📝 Explicação para a professora:**
- "Este comando compila nosso contrato Solidity para bytecode"
- "O arquivo `compile.js` usa o compilador solc versão 0.7.6"
- "Gera o arquivo `build/PatientRegistry.json` com ABI e bytecode"

#### 2.2 - Fazer Deploy no Ganache
```bash
npm run deploy
```

**📝 Explicação para a professora:**
- "Este comando deploya o contrato na blockchain local (Ganache)"
- "Usa a primeira conta do Ganache como deployer"
- "Gera o arquivo `deployed-contract.json` com endereço do contrato"
- "Mostra o endereço final onde o contrato foi deployado"

---

### **ETAPA 3: DEMONSTRAÇÃO DO FRONT-END (15 minutos)**

#### 3.1 - Iniciar o Servidor Web
```bash
npm run serve
```

**📝 Explicação para a professora:**
- "Inicia um servidor HTTP local na porta 8080"
- "Serve os arquivos estáticos (HTML, CSS, JS)"
- "Permite acesso via navegador"

#### 3.2 - Abrir no Navegador
- Acesse: **http://localhost:8080**

**📝 Pontos para destacar:**
- Interface moderna e responsiva
- Conexão automática com o Ganache
- Dashboard com estatísticas em tempo real

#### 3.3 - Demonstrar Funcionalidades

**A) CADASTRO DE PACIENTE VÁLIDO:**
```
Nome: Maria Silva Santos
CPF: 123.456.789-01 (será formatado automaticamente)
Idade: 25
Endereço: Rua das Flores, 123
```

**B) TENTAR CADASTRO INVÁLIDO (idade):**
```
Nome: Pedro Junior
CPF: 987.654.321-00
Idade: 10 (deve dar erro - menor que 13)
```

**C) TENTAR CPF DUPLICADO:**
- Usar o mesmo CPF do primeiro cadastro
- Mostrar mensagem de erro

**D) BUSCAR PACIENTE:**
- Digite o CPF do primeiro paciente
- Mostrar dados recuperados

---

## 🔍 EXPLICAÇÃO TÉCNICA DOS CÓDIGOS

### **1. CONTRATO SOLIDITY (`PatientRegistry.sol`)**

```solidity
// Estrutura que define um paciente
struct Patient {
    string nome;      // Nome completo
    string cpf;       // CPF como identificador único
    uint256 idade;    // Idade em anos
    string endereco;  // Endereço (opcional)
    bool exists;      // Flag para verificar se existe
}
```

**📝 Explicação:**
- **Struct**: Estrutura de dados que agrupa informações relacionadas
- **mapping**: Como um dicionário, mapeia CPF → dados do paciente
- **modifier**: Validações automáticas antes de executar funções

```solidity
// Validações automáticas
modifier validPatientData(string memory _nome, string memory _cpf, uint256 _idade) {
    require(bytes(_nome).length > 0, "Nome nao pode estar vazio");
    require(bytes(_cpf).length > 0, "CPF nao pode estar vazio");
    require(_idade > 12, "Idade deve ser maior que 12 anos");
    require(!patients[_cpf].exists, "CPF ja cadastrado");
    _;
}
```

### **2. SCRIPTS DE AUTOMAÇÃO**

**`compile.js`** - Compila o contrato:
```javascript
// Lê o arquivo Solidity
const source = fs.readFileSync(contractPath, 'utf8');

// Configura o compilador
const input = {
    language: 'Solidity',
    sources: { 'PatientRegistry.sol': { content: source } },
    settings: { outputSelection: { '*': { '*': ['*'] } } }
};

// Compila e salva
const output = JSON.parse(solc.compile(JSON.stringify(input)));
```

**`deploy.js`** - Faz deploy:
```javascript
// Conecta ao Ganache
const web3 = new Web3('http://localhost:7545');

// Deploy do contrato
const deployedContract = await contract
    .deploy({ data: '0x' + contractJson.bytecode })
    .send({ from: accounts[0], gas: 3000000 });
```

### **3. FRONT-END (Web3.js)**

**Conexão com blockchain:**
```javascript
// Conecta ao Ganache
web3 = new Web3('http://localhost:7545');

// Carrega contrato deployado
const contractInfo = await fetch('./deployed-contract.json');
contract = new web3.eth.Contract(contractInfo.abi, contractInfo.address);
```

**Cadastro de paciente:**
```javascript
// Chama função do contrato
await contract.methods.registerPatient(nome, cpf, idade, endereco)
    .send({ from: accounts[0], gas: 300000 });
```

---

## 🎭 ROTEIRO DE APRESENTAÇÃO (20 minutos)

### **INTRODUÇÃO (3 min):**
- "Desenvolvimento de sistema blockchain para área da saúde"
- "Demonstra imutabilidade e transparência dos dados"
- "Validações de regras de negócio em smart contract"

### **DEMONSTRAÇÃO TÉCNICA (12 min):**
1. **Mostrar código Solidity** (3 min)
   - Explicar struct Patient
   - Mostrar validações
   - Destacar mapping para busca por CPF

2. **Processo de deploy** (3 min)
   - Compilar contrato
   - Deploy no Ganache
   - Mostrar endereço gerado

3. **Interface web** (6 min)
   - Cadastrar paciente válido
   - Tentar cadastros inválidos
   - Buscar paciente
   - Mostrar lista completa

### **BENEFÍCIOS DA BLOCKCHAIN (3 min):**
- **Imutabilidade**: Dados não podem ser alterados
- **Transparência**: Todas as transações são auditáveis
- **Descentralização**: Não depende de servidor central
- **Validações**: Regras programadas no contrato

### **CONSIDERAÇÕES FUTURAS (2 min):**
- Deploy em rede pública (testnet)
- Integração com carteiras digitais
- Permissões de acesso (apenas médicos)
- Histórico médico completo

---

## 📊 DADOS PARA APRESENTAÇÃO

**Métricas do Projeto:**
- **Linguagens**: Solidity (contrato), JavaScript (front-end)
- **Linhas de código**: ~300 (contrato + scripts + front-end)
- **Validações**: 4 regras de negócio implementadas
- **Funções**: 6 funções públicas no contrato
- **Gas utilizado**: ~300,000 por transação

**Arquivos importantes:**
```
patient-registry/
├── contracts/PatientRegistry.sol  ← Contrato principal
├── index.html                     ← Interface web
├── compile.js                     ← Script de compilação
├── deploy.js                      ← Script de deploy
├── package.json                   ← Dependências
└── deployed-contract.json         ← Info do contrato
```

---

## 🔧 COMANDOS DE EMERGÊNCIA

Se algo der errado durante a apresentação:

```bash
# Recompilar tudo
npm run compile && npm run deploy

# Verificar conexão Ganache
# (deve mostrar contas disponíveis)
node -e "const Web3=require('web3'); const web3=new Web3('http://localhost:7545'); web3.eth.getAccounts().then(console.log)"

# Iniciar servidor em porta alternativa
npx http-server . -p 8081 -c-1
```

---

## ✨ PONTOS FORTES PARA DESTACAR

1. **Código Limpo**: Estrutura organizada e comentada
2. **Validações Robustas**: Todas as regras de negócio implementadas
3. **Interface Amigável**: Design moderno e responsivo
4. **Automação**: Scripts para facilitar deploy e testes
5. **Documentação**: README completo e comentários no código
6. **Funcionamento Real**: Sistema 100% funcional na blockchain

**🎯 FRASE DE IMPACTO PARA FINALIZAR:**
*"Este projeto demonstra como a tecnologia blockchain pode revolucionar o armazenamento de dados médicos, garantindo segurança, transparência e imutabilidade das informações dos pacientes."*