# Python Banking System

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Tests](https://img.shields.io/badge/Validated_tests-14-brightgreen)
![Project](https://img.shields.io/badge/Project-Educational-blue)

[Português](#portugues) | [English](#english)

## Portugues

### Visão geral

Sistema bancário educacional desenvolvido como parte da
Formação Python Developer da DIO.

O projeto consolida conceitos de lógica de programação,
programação estruturada, funções, estruturas de dados
e validação de regras de negócio.

### Funcionalidades

- Cadastro de usuários com CPF único.
- Criação de contas vinculadas a usuários.
- Listagem de contas.
- Depósitos.
- Saques com limite de valor e quantidade.
- Consulta de extrato.

### Arquitetura

```mermaid
flowchart TD
    A[Menu CLI] --> B[Funcoes de cadastro]
    A --> C[Funcoes bancarias]
    B --> D[Usuarios e contas]
    C --> E[Saldo e extrato]
    C --> F[Validacao de regras]
```

### Tecnologias

- Python 3
- Biblioteca padrão
- unittest
- Git e GitHub

Não são necessárias dependências externas para a aplicação.

### Estrutura

```text
.
|-- sistema-bancario-python/
|   `-- sistema-bancario-python/
|       `-- banco.py
|-- tests/
|   `-- test_banco.py
`-- README.md
```

### Execução

Na raiz do repositório:

```powershell
python ./sistema-bancario-python/sistema-bancario-python/banco.py
```

### Testes automatizados

```powershell
python -B tests/test_banco.py
```

A suíte contém 14 testes aprovados, abrangendo:

- Depósitos válidos e inválidos.
- Preservação do extrato anterior.
- Saques válidos e inválidos.
- Saldo insuficiente.
- Limites de saque.
- Quantidade máxima de saques.
- Consulta de usuários existentes e inexistentes.

Validação realizada em ambiente isolado com Python 3.13.

### Limitações

Os dados são mantidos em memória durante a execução.

Não existe integração com instituições financeiras,
persistência em banco de dados ou autenticação bancária real.

A suíte não cobre integralmente o menu interativo
e todos os fluxos de cadastro.

### Evoluções possíveis

- Persistência em banco de dados.
- Transferências entre contas.
- Interface gráfica ou API.
- Ampliação da cobertura de testes.

## English

### Overview

An educational command-line banking simulation developed
as part of the DIO Python Developer training program.

### Features

- User registration with unique CPF.
- Account creation and listing.
- Deposits and withdrawals.
- Withdrawal amount and count limits.
- Transaction statements.

### Technology

Python, standard library, unittest, Git and GitHub.

No third-party runtime dependencies are required.

### Running and testing

Use the commands in the Portuguese section to start
the application and execute its automated tests.

Validation: 14 tests passed in an isolated Python 3.13
environment.

### Limitations

Data is stored in memory. This is not a real banking
application and must not be used to process real
financial transactions.

Interactive menu and registration flows are not fully
covered by the current test suite.

### Credits

Original educational context: DIO Python Developer training.

Ricardo Santos - [GitHub](https://github.com/Wricardo81)
