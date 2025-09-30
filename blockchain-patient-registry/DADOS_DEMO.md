# DADOS PARA DEMONSTRAÇÃO

## Pacientes para Cadastro (Use durante a apresentação)

### PACIENTES VÁLIDOS

**Paciente 1:**
```
Nome: Maria Silva Santos
CPF: 123.456.789-01
Idade: 28
Endereço: Rua das Flores, 123, Centro
```

**Paciente 2:**
```
Nome: João Carlos Oliveira
CPF: 987.654.321-00
Idade: 35
Endereço: Av. Paulista, 1000, São Paulo
```

**Paciente 3:**
```
Nome: Ana Beatriz Costa
CPF: 111.222.333-44
Idade: 22
Endereço: Rua das Palmeiras, 456
```

### CASOS DE ERRO (Para demonstrar validações)

**Erro - Idade menor que 13:**
```
Nome: Pedro Junior Silva
CPF: 555.666.777-88
Idade: 10
Endereço: Rua das Acácias, 789
```
*Resultado esperado*: "Idade deve ser maior que 12 anos"

**Erro - Nome vazio:**
```
Nome: (deixar vazio)
CPF: 444.333.222-11
Idade: 25
Endereço: Rua das Orquídeas, 321
```
*Resultado esperado*: "Nome não pode estar vazio"

**Erro - CPF duplicado:**
```
Nome: Carlos Mendes
CPF: 123.456.789-01 (mesmo do Paciente 1)
Idade: 30
Endereço: Rua Nova, 999
```
*Resultado esperado*: "CPF já cadastrado"

## CPFs para Busca

Depois de cadastrar os pacientes válidos, use estes CPFs para demonstrar a busca:

- `123.456.789-01` → Maria Silva Santos
- `987.654.321-00` → João Carlos Oliveira  
- `111.222.333-44` → Ana Beatriz Costa

## Roteiro Sugerido de Demonstração

1. **Mostrar Dashboard vazio** (0 pacientes)
2. **Cadastrar Paciente 1** (sucesso)
3. **Tentar cadastrar com idade inválida** (erro)
4. **Cadastrar Paciente 2** (sucesso)
5. **Tentar CPF duplicado** (erro)
6. **Buscar Paciente 1 por CPF** (sucesso)
7. **Cadastrar Paciente 3** (sucesso)
8. **Mostrar lista completa** (3 pacientes)
9. **Atualizar estatísticas** (dashboard)

## Dicas para Apresentação

- **Formatação automática**: Digite o CPF sem pontos/traços, o sistema formata
- **Validação em tempo real**: Erros aparecem imediatamente
- **Transações blockchain**: Cada cadastro gera uma transação no Ganache
- **Persistência**: Dados ficam salvos na blockchain local
- **Busca rápida**: Consulta direta por CPF é instantânea