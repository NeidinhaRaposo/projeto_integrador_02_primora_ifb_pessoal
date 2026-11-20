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

## 📅 Continuação da integração — 17/11/2026

### 🔐 Correção da autenticação no PostgreSQL

A falha de autenticação identificada na sessão anterior foi solucionada mediante a redefinição da senha do usuário `primora_user` no PostgreSQL e a configuração da variável de ambiente `PRIMORA_DB_PASSWORD`.

A conexão foi testada e estabelecida com sucesso.

### 🗄️ Execução da integração

O script `scripts/integracao_postgresql.py` foi executado com sucesso, realizando a importação dos dados tratados para o PostgreSQL.

**Resultados obtidos:**

- Clientes carregados do CSV: **47**
- Clientes inseridos na primeira execução: **47**
- Total de clientes no banco: **48**
- Registro adicional: **1 cliente de teste (`TESTE002`)**
- Clientes inseridos na segunda execução: **0**

A segunda execução confirmou que a integração evita a duplicação de clientes já cadastrados, utilizando `ON CONFLICT (id_cliente) DO NOTHING`.

### 👥 Verificação dos vendedores

A consulta ao banco confirmou a distribuição dos clientes:

| Vendedor | Clientes |
|---|---:|
| Bruno Almeida | 10 |
| Camila Torres | 14 |
| Diego Martins | 11 |
| Juliana Reis | 9 |
| Rafael Souza | 3 |
| Vendedor Teste | 1 |
| **Total** | **48** |

A verificação dos relacionamentos entre clientes e vendedores identificou **0 clientes sem vendedor correspondente**.

### 📍 Verificação dos CEPs ausentes

A consulta ao PostgreSQL identificou **14 clientes com CEP nulo**:

- **13 clientes** provenientes do CSV tratado.
- **1 cliente de teste**, identificado como `TESTE002`.

O resultado está de acordo com a análise anterior dos dados tratados.

### ✅ Conclusão dos testes

A integração com o PostgreSQL foi executada e validada com sucesso.

Foram confirmados o carregamento dos 47 clientes tratados, a associação aos vendedores, a preservação dos valores ausentes de CEP e a prevenção de inserções duplicadas.

Os registros de teste existentes foram preservados para manter o histórico das verificações realizadas.

### 🔎 Registro detalhado dos procedimentos e testes — 17/11/2026

#### 1. Diagnóstico da autenticação

A sessão foi retomada com a investigação da falha de autenticação identificada em 16/11/2026.

Inicialmente, foi verificado se o usuário `primora_user` possuía uma senha cadastrada no PostgreSQL:

```bash
sudo -u postgres psql -tAc "SELECT rolpassword IS NOT NULL FROM pg_authid WHERE rolname = 'primora_user';"
```

**Resultado:** `t` (`true`), indicando que o usuário já possuía senha cadastrada. O resultado não permitia verificar se a senha conhecida correspondia à senha armazenada.

#### 2. Redefinição da senha

Foi acessado o console administrativo do PostgreSQL:

```bash
sudo -u postgres psql
```

Em seguida, foi executado:

```sql
\password primora_user
```

A senha foi informada duas vezes, conforme solicitado pelo PostgreSQL. O console foi encerrado com:

```sql
\q
```

A senha não foi registrada na documentação por motivos de segurança.

#### 3. Configuração da variável de ambiente

Após a redefinição, uma tentativa de conexão retornou:

```text
fe_sendauth: no password supplied
```

Foi identificado que a variável de ambiente `PRIMORA_DB_PASSWORD` não estava configurada no terminal utilizado.

A variável foi definida por meio de entrada protegida, sem exibir a senha durante a digitação:

```bash
read -s -p "Senha do primora_user: " PRIMORA_DB_PASSWORD; echo; export PRIMORA_DB_PASSWORD
```

Essa configuração foi aplicada à sessão atual do terminal, sem inserir a senha diretamente no código-fonte.

#### 4. Teste isolado de conexão

Foi executado:

```bash
python -c "from scripts.integracao_postgresql import conectar_postgresql; conexao = conectar_postgresql(); conexao.close()"
```

**Resultado:**

```text
Conexão com PostgreSQL estabelecida com sucesso.
```

A conexão foi estabelecida e encerrada corretamente.

#### 5. Verificação de sintaxe

O script foi submetido à verificação de compilação:

```bash
python -m py_compile scripts/integracao_postgresql.py
```

**Resultado:** execução sem mensagens de erro.

Esse teste confirmou que o arquivo não apresentava erros de sintaxe detectados pelo compilador Python.

#### 6. Primeira execução da integração

Com a conexão funcionando, foi executado:

```bash
python scripts/integracao_postgresql.py
```

**Saída obtida:**

```text
Clientes carregados: 47
Conexão com PostgreSQL estabelecida com sucesso.
Clientes inseridos no PostgreSQL: 47
Integração concluída com sucesso.
```

A execução confirmou a inserção dos 47 registros provenientes do CSV tratado.

#### 7. Conferência da quantidade de clientes

Foi realizada uma consulta direta à tabela `vendas_cliente`:

```bash
sudo -u postgres psql -d primora_db -c "SELECT COUNT(*) AS total_clientes FROM vendas_cliente;"
```

**Resultado:** 48 clientes.

A diferença em relação ao CSV corresponde ao registro `TESTE002`, anteriormente cadastrado para testes.

#### 8. Verificação da integridade dos relacionamentos

Foi executada uma consulta com `LEFT JOIN` entre as tabelas `vendas_cliente` e `vendas_vendedor`:

```sql
SELECT COUNT(*) AS clientes_sem_vendedor
FROM vendas_cliente c
LEFT JOIN vendas_vendedor v
    ON c.vendedor_id = v.id_vendedor
WHERE v.id_vendedor IS NULL;
```

**Resultado:** 0 clientes sem vendedor correspondente.

A consulta confirmou que todos os 48 registros possuíam associação válida com vendedores cadastrados.

#### 9. Teste de execução repetida

O script de integração foi executado novamente:

```bash
python scripts/integracao_postgresql.py
```

**Saída obtida:**

```text
Clientes carregados: 47
Conexão com PostgreSQL estabelecida com sucesso.
Clientes inseridos no PostgreSQL: 0
Integração concluída com sucesso.
```

Nenhum registro adicional foi inserido. O comportamento confirmou que a instrução `ON CONFLICT (id_cliente) DO NOTHING` impediu a duplicação dos clientes existentes.

Esse mecanismo evita novas inserções para identificadores já cadastrados, mas não atualiza automaticamente os dados desses clientes.

#### 10. Consulta detalhada dos vendedores

Foi executada uma consulta agrupando os clientes por vendedor, com `LEFT JOIN`, `COUNT` e `GROUP BY`.

O resultado apresentou seis vendedores cadastrados: cinco provenientes do CSV tratado e um vendedor de teste.

As quantidades foram conferidas com a distribuição registrada na seção anterior, totalizando 48 clientes.

#### 11. Verificação dos CEPs nulos

Foi executada a consulta:

```bash
sudo -u postgres psql -d primora_db -c "SELECT COUNT(*) AS clientes_sem_cep FROM vendas_cliente WHERE cep_normalizado IS NULL;"
```

**Resultado:** 14 clientes com CEP nulo.

Como o CSV tratado possuía 13 clientes sem CEP, foi realizada uma consulta adicional para identificar os registros:

```bash
sudo -u postgres psql -d primora_db -c "SELECT id_cliente, razao_social FROM vendas_cliente WHERE cep_normalizado IS NULL ORDER BY id_cliente;"
```

Foram identificados os seguintes registros:

| ID | Razão social |
|---|---|
| CLI0006 | Casa das Tintas Ipê |
| CLI0007 | Distribuidora Popular Centro-Oeste |
| CLI0013 | Loja Fatima Confecções |
| CLI0014 | Depósito São Roque |
| CLI0019 | Bazar Flor de Lis |
| CLI0024 | Loja de Utilidades Girassol |
| CLI0025 | Empório do Produtor |
| CLI0026 | Mercadinho Recanto Feliz |
| CLI0027 | Casa da Limpeza Total |
| CLI0031 | Distribuidora Vale do Alvorada |
| CLI0034 | Comercial Duas Palmeiras |
| CLI0046 | Armazém Boa Colheita |
| CLI0047 | Mercadinho Sem Endereço Completo |
| TESTE002 | Cliente Protegido |

A consulta confirmou que os 13 registros sem CEP do CSV foram preservados como valores nulos e que o décimo quarto registro correspondia ao cliente de teste.

#### 12. Revisão dos comentários do script

Foi realizada uma revisão das sete funções do arquivo `scripts/integracao_postgresql.py`.

A documentação interna das funções foi considerada suficiente para explicar suas responsabilidades. Foram identificados dois comentários com recuo diferente dos demais na função `preparar_clientes()`.

A padronização visual dos comentários, incluindo a preferência por comentários sem espaço após `#`, ficou para revisão posterior.

#### 13. Situação ao final dos testes

A falha de autenticação da sessão anterior foi solucionada, e a integração foi executada com sucesso.

Foram verificados o carregamento dos dados, a inserção no PostgreSQL, a contagem de registros, os relacionamentos com vendedores, o tratamento dos CEPs ausentes e o comportamento em execuções repetidas.

**Resultado final:** integração funcional e testes realizados com sucesso em 17/11/2026.

**Observação:** as verificações registradas comprovam os comportamentos testados nesta sessão; não representam uma validação integral de todos os componentes da API ou do projeto.

### 14. Recuperação do ambiente e validação da integração — 20/11/2026

#### Problema identificado

Após a atualização do Linux, a execução de `scripts/integracao_postgresql.py` apresentou o erro `ModuleNotFoundError: No module named 'pandas'`.

A investigação identificou que o ambiente virtual `.venv`, criado originalmente para Python 3.12, passou a executar Python 3.14.4 porque seu link simbólico apontava para `/usr/bin/python3`.

Também foram identificadas falhas ao tentar utilizar `pip` e `ensurepip` com o interpretador incorreto.

#### Correção do ambiente virtual

Foi confirmada a presença das bibliotecas Pandas, NumPy, pip e Psycopg em `.venv/lib/python3.12/site-packages/`.

O link simbólico foi corrigido com:

    ln -sfn /usr/bin/python3.12 .venv/bin/python3

Após a correção, o ambiente voltou a utilizar Python 3.12.3, e a importação do Pandas 3.1.0 foi validada com sucesso.

#### Recuperação da autenticação PostgreSQL

A primeira tentativa de integração apresentou o erro `fe_sendauth: no password supplied`.

Foi identificado que a variável de ambiente `PRIMORA_DB_PASSWORD` não estava definida na sessão.

A autenticação foi testada com sucesso após o fornecimento da senha.

Para permitir conexões futuras sem repetir esse procedimento, foi criado o arquivo `~/.pgpass`, fora dos repositórios do projeto, com permissão `600`.

A conexão foi validada sem a variável `PRIMORA_DB_PASSWORD`, utilizando o comando `psql` e, posteriormente, o próprio script Python.

#### Resultado dos testes

A execução final apresentou:

    Clientes carregados: 47
    Conexão com PostgreSQL estabelecida com sucesso.
    Clientes inseridos no PostgreSQL: 0
    Integração concluída com sucesso.

O resultado confirmou que os clientes já estavam cadastrados e que a reexecução não gerou duplicações.

O aviso de incompatibilidade de collation entre as versões 2.39 e 2.43 permaneceu registrado para avaliação posterior, sem impedir as operações realizadas.

#### Situação final

Ambiente virtual recuperado, autenticação PostgreSQL configurada por meio de `~/.pgpass` e integração validada com sucesso em 20/11/2026.

