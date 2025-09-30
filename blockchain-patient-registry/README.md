# Sistema de Cadastro de Pacientes - Blockchain

Sistema descentralizado para cadastro e consulta de pacientes usando **Ethereum/Solidity** e **Web3.js**.

> � **Para apresentação**: Consulte o arquivo `GUIA_APRESENTACAO.md` com roteiro completo

## Início Rápido

### 1. Instalar Dependências
```bash
npm install
```

### 2. Iniciar Ganache
- Abra o Ganache na porta **7545**
- Certifique-se de que há contas com ETH

### 3. Deploy do Contrato
```bash
npm run compile    # Compila o contrato
npm run deploy     # Faz deploy no Ganache
```

### 4. Executar Sistema
```bash
npm run serve      # Inicia servidor web
```
**Acesse**: http://localhost:8080

## 📁 Estrutura do Projeto

```
patient-registry/
├── contracts/
│   └── PatientRegistry.sol    # Contrato inteligente
├── build/
│   └── PatientRegistry.json   # Contrato compilado
├── index.html                 # Interface web
├── compile.js                 # Script de compilação
├── deploy.js                  # Script de deploy
├── package.json              # Dependências
├── deployed-contract.json    # Info do contrato deployado
└── README.md                 # Este arquivo
```

## 🔧 Funcionalidades

### Contrato Inteligente (PatientRegistry.sol)

- **Cadastro de Pacientes**: Nome, CPF, Idade, Endereço
- **Validações**:
  - Nome não pode estar vazio
  - CPF não pode estar vazio e deve ser único
  - Idade deve ser maior que 12 anos
- **Consultas**:
  - Buscar paciente por CPF
  - Listar todos os pacientes
  - Verificar se CPF existe
  - Contar total de pacientes

### Interface Web

- **Cadastro**: Formulário para registrar novos pacientes
- **Busca**: Consulta individual por CPF
- **Listagem**: Visualização de todos os pacientes
- **Estatísticas**: Total de pacientes, network ID, último bloco
- **Validações**: Formatação de CPF, validação de idade
- **Feedback**: Mensagens de sucesso e erro

## 📊 Como Usar

### 1. Cadastrar Paciente

1. Preencha o formulário "Cadastrar Novo Paciente"
2. **Nome**: Obrigatório, não pode estar vazio
3. **CPF**: Obrigatório, formato automático (000.000.000-00)
4. **Idade**: Obrigatório, mínimo 13 anos
5. **Endereço**: Opcional
6. Clique em "Cadastrar Paciente"

### 2. Buscar Paciente

1. Digite o CPF no campo de busca
2. Clique em "Buscar"
3. Os dados do paciente serão exibidos

### 3. Ver Todos os Pacientes

- A lista é carregada automaticamente
- Use "Atualizar Lista" para recarregar

## ⚠️ Validações

- **Nome**: Não pode estar vazio
- **CPF**: Deve ter 11 dígitos e ser único
- **Idade**: Deve ser maior que 12 anos
- **CPF Único**: Cada CPF só pode ser cadastrado uma vez

## 🛠️ Comandos Úteis

```bash
# Compilar contrato
npm run compile

# Deploy do contrato
npm run deploy

# Compilar e fazer deploy
npm run build

# Servir o front-end
npm run serve
```

## 🔍 Troubleshooting

### Erro de Conexão

- Verifique se o Ganache está rodando na porta 7545
- Confirme que há contas disponíveis no Ganache

### Contrato não encontrado

- Execute `npm run deploy` novamente
- Verifique se o arquivo `deployed-contract.json` foi criado

### Transação falhou

- Verifique se há ETH suficiente na conta
- Confirme se os dados estão válidos
- Verifique o console do navegador para detalhes

## 📝 Notas Técnicas

- **Rede**: Ganache (local)
- **Solidity**: ^0.8.0
- **Web3.js**: ^1.10.4
- **Gas Limit**: 300,000 para cadastro
- **Gas Price**: 20 Gwei

## 🎯 Próximos Passos

- Adicionar autenticação por carteira
- Implementar permissões (apenas médicos podem cadastrar)
- Adicionar histórico médico
- Interface para edição de dados
- Deploy em testnet (Sepolia, Goerli)