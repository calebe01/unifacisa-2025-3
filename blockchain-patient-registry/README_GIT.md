# Sistema de Cadastro de Pacientes - Blockchain

Sistema descentralizado para cadastro e consulta de pacientes usando Ethereum/Solidity e Web3.js.

## Sobre o Projeto

Este é um projeto acadêmico que demonstra a aplicação da tecnologia blockchain na área da saúde, implementando um sistema de cadastro de pacientes com validações de regras de negócio diretamente no contrato inteligente.

## Tecnologias Utilizadas

- **Solidity** ^0.7.6 - Linguagem para contratos inteligentes
- **Web3.js** - Biblioteca para interação com blockchain
- **HTML/CSS/JavaScript** - Interface web
- **Node.js** - Ambiente de desenvolvimento
- **Ganache** - Blockchain local para desenvolvimento

## Funcionalidades

- Cadastro de pacientes com validações
- Consulta individual por CPF
- Listagem de todos os pacientes
- Interface web responsiva
- Validações de regras de negócio:
  - Nome obrigatório
  - CPF único
  - Idade maior que 12 anos

## Instalação e Execução

### Pré-requisitos

- Node.js (versão 14+)
- Ganache CLI ou GUI
- Navegador web moderno

### Passos

1. **Clone o repositório:**
```bash
git clone <url-do-repositorio>
cd patient-registry
```

2. **Instale as dependências:**
```bash
npm install
```

3. **Configure o Ganache:**
- Inicie o Ganache na porta 7545
- Certifique-se de que há contas com ETH disponível

4. **Compile e faça deploy do contrato:**
```bash
npm run compile
npm run deploy
```

5. **Execute o front-end:**
```bash
npm run serve
```

6. **Acesse a aplicação:**
- Abra http://localhost:8080 no navegador

## Scripts Disponíveis

- `npm run compile` - Compila o contrato Solidity
- `npm run deploy` - Faz deploy do contrato no Ganache
- `npm run serve` - Inicia servidor web local

## Estrutura do Projeto

```
patient-registry/
├── contracts/           # Contratos Solidity
│   └── PatientRegistry.sol
├── build/              # Contratos compilados
├── compile.js          # Script de compilação
├── deploy.js           # Script de deploy
├── index.html          # Interface web
├── package.json        # Dependências e scripts
├── GUIA_APRESENTACAO.md # Guia para apresentação
├── DADOS_DEMO.md       # Dados de exemplo
└── README.md           # Este arquivo
```

## Validações Implementadas

- **Nome**: Não pode estar vazio
- **CPF**: Não pode estar vazio e deve ser único
- **Idade**: Deve ser maior que 12 anos
- **Endereço**: Campo opcional

## Como Usar

1. **Cadastrar Paciente:**
   - Preencha o formulário com dados válidos
   - O CPF será formatado automaticamente
   - Aguarde confirmação da transação

2. **Buscar Paciente:**
   - Digite o CPF no campo de busca
   - Clique em "Buscar" para ver os dados

3. **Ver Todos os Pacientes:**
   - A lista é carregada automaticamente
   - Use "Atualizar Lista" se necessário

## Demonstração

Para uma demonstração completa, consulte:
- `GUIA_APRESENTACAO.md` - Roteiro de apresentação
- `DADOS_DEMO.md` - Exemplos de dados para teste

## Autor

Projeto desenvolvido para disciplina de Blockchain

## Licença

MIT License - veja o arquivo LICENSE para detalhes