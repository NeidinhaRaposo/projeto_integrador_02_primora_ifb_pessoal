# 🐘 Integração dos Dados Tratados com PostgreSQL

**Projeto:** Primora — Projeto Integrador II  
**Data:** 16/11/2026  
**Responsável:** Neidiman Raposo Lima  
**Status:** Em desenvolvimento — integração ainda não executada

## 🎯 Objetivo

Desenvolver a integração entre o arquivo CSV de clientes tratados e o banco de dados PostgreSQL utilizado pela API Django do projeto Primora.

A integração deve permitir o cadastro dos vendedores responsáveis e a inserção dos clientes, respeitando os campos definidos no banco de dados e evitando duplicações.

## 🛠️ Preparação do ambiente

Foi instalada a biblioteca `psycopg`, necessária para estabelecer a comunicação entre Python e PostgreSQL.

O arquivo `requirements.txt` foi atualizado com as dependências do ambiente virtual.

Foi criado o script:

`scripts/integracao_postgresql.py`

A configuração da conexão utiliza variáveis de ambiente, evitando a inclusão direta da senha no código-fonte.

## 🗃️ Estrutura do banco de dados

Banco utilizado: `primora_db`  
Usuário de conexão: `primora_user`

Tabelas envolvidas:

- `vendas_vendedor`: armazena os vendedores.
- `vendas_cliente`: armazena os clientes e sua associação aos vendedores.

A estrutura existente foi consultada para adequar os dados do CSV aos campos esperados pela API Django.

Os registros de teste existentes foram preservados.

## 📊 Preparação dos dados

Arquivo de origem:

`dados/tratados/clientes_tratados.csv`

**Total de clientes carregados: 47.**

Foram implementadas rotinas para:

1. Carregar o CSV tratado com separador `;`.
2. Consultar os vendedores cadastrados no PostgreSQL.
3. Cadastrar vendedores ainda não existentes.
4. Relacionar os clientes aos identificadores de seus vendedores.
5. Remover a pontuação dos CNPJs, preservando seus 14 dígitos.
6. Remover a pontuação dos CEPs.
7. Adequar os nomes das colunas à estrutura do banco.
8. Converter valores ausentes em `None`, para representação como `NULL` no PostgreSQL.
9. Preparar a inserção de clientes sem duplicar registros existentes.

As inconsistências previamente identificadas nos dados não foram corrigidas artificialmente. Sua identificação permanece registrada nas auditorias do projeto.

## 💻 Funções implementadas

O script contém as seguintes funções:

| Função | Finalidade |
|---|---|
| `carregar_clientes()` | Carregar os dados tratados do CSV. |
| `conectar_postgresql()` | Estabelecer conexão com o banco PostgreSQL. |
| `consultar_vendedores()` | Consultar vendedores existentes. |
| `cadastrar_vendedores()` | Inserir vendedores ausentes. |
| `preparar_clientes()` | Normalizar e organizar os dados para inserção. |
| `inserir_clientes()` | Inserir clientes sem duplicar identificadores existentes. |
| `main()` | Coordenar a execução da integração. |

A inserção utiliza `ON CONFLICT (id_cliente) DO NOTHING`, para preservar registros que já existam com o mesmo identificador.

## 🧪 Testes realizados

Foram executadas verificações durante o desenvolvimento:

| Verificação | Resultado |
|---|---|
| Carregamento do CSV | 47 clientes |
| Preparação dos clientes | 47 registros |
| Clientes sem vendedor associado no teste de preparação | 0 |
| CEPs ausentes | 13 |
| Compilação do script Python | Sem erros de sintaxe |
| Conexão com PostgreSQL | Falha de autenticação |

O teste de associação dos vendedores utilizou um mapeamento temporário, sem realizar cadastros no banco.

## ⚠️ Pendência identificada

Durante o teste de conexão, o PostgreSQL retornou:

`FATAL: password authentication failed for user "primora_user"`

A falha também ocorreu em uma tentativa de conexão direta utilizando o `psql`.

Foi confirmada a existência dos usuários `postgres` e `primora_user`.

**Ainda não foi determinada a causa da falha de autenticação.**

Nenhuma alteração de senha foi realizada nesta sessão.

## 📌 Próximas etapas

1. Verificar e corrigir a autenticação do usuário `primora_user`.
2. Testar novamente a conexão com PostgreSQL.
3. Executar a integração completa.
4. Conferir a quantidade de vendedores e clientes inseridos.
5. Verificar a integridade dos relacionamentos entre clientes e vendedores.
6. Revisar e complementar os comentários explicativos do script.
7. Atualizar esta documentação com os resultados da execução.

## ✅ Conclusão da sessão

A estrutura de integração entre Python, CSV e PostgreSQL foi desenvolvida, e os 47 clientes passaram pelos testes de preparação.

**A inserção dos clientes no PostgreSQL permanece pendente**, devido à falha de autenticação identificada.

O trabalho realizado nesta sessão foi preservado para continuidade.