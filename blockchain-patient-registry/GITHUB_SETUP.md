# Instruções para Conectar ao GitHub

## Repositório Git Criado com Sucesso! ✅

Seu projeto já está versionado localmente. Para compartilhar no GitHub:

## 1. Criar Repositório no GitHub

1. Acesse: https://github.com
2. Faça login com sua conta
3. Clique em "New repository" (botão verde)
4. Nome sugerido: `patient-registry-blockchain`
5. Descrição: "Sistema de cadastro de pacientes em blockchain usando Solidity e Web3.js"
6. Deixe como **Public** (para apresentação)
7. **NÃO** marque "Initialize with README" (já temos um)
8. Clique em "Create repository"

## 2. Conectar Repositório Local ao GitHub

Após criar no GitHub, execute estes comandos no terminal:

```bash
# Adicionar o remote do GitHub (substitua SEU_USUARIO pelo seu username)
git remote add origin https://github.com/SEU_USUARIO/patient-registry-blockchain.git

# Fazer push do código
git branch -M main
git push -u origin main
```

**Exemplo com seu usuário (ajuste se necessário):**
```bash
git remote add origin https://github.com/calebe01/patient-registry-blockchain.git
git branch -M main  
git push -u origin main
```

## 3. Configuração Atual do Git

- **Usuário**: calebe01
- **Email**: calebedepsn@gmail.com
- **Branch**: master
- **Arquivos commitados**: 12 files, 6625+ linhas
- **Status**: Working tree clean ✅

## 4. Estrutura do Repositório

```
patient-registry/
├── .gitignore                  # Arquivos ignorados pelo Git
├── contracts/PatientRegistry.sol  # Contrato principal
├── index.html                  # Interface web
├── compile.js & deploy.js      # Scripts de automação
├── package.json               # Dependências
├── GUIA_APRESENTACAO.md       # Roteiro de apresentação
├── DADOS_DEMO.md             # Exemplos para teste
├── README.md                 # Documentação principal
└── STATUS.md                 # Status do projeto
```

## 5. Próximos Passos

1. **Criar repositório no GitHub** (passo 1)
2. **Conectar e fazer push** (passo 2)
3. **Compartilhar link** com a professora
4. **Apresentar** usando o GUIA_APRESENTACAO.md

## 6. Comandos Git Úteis

```bash
# Ver histórico de commits
git log --oneline

# Ver status atual
git status

# Fazer novos commits (se fizer alterações)
git add .
git commit -m "Descrição das alterações"
git push
```

## 7. Link Final

Após fazer o push, seu repositório estará disponível em:
`https://github.com/SEU_USUARIO/patient-registry-blockchain`

**Substitua SEU_USUARIO pelo seu username do GitHub**

---

**🎯 REPOSITÓRIO PRONTO PARA COMPARTILHAR!**