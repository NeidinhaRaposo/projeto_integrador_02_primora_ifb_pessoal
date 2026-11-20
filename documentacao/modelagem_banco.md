# Modelagem do Banco de Dados — Primora

**Data:** 20/11/2026  
**Banco de dados:** PostgreSQL — `primora_db`

## 1. Objetivo

Documentar o Modelo Entidade-Relacionamento (MER) e o Diagrama Entidade-Relacionamento (DER) do Projeto Integrador Primora, conforme solicitado pelo professor.

A modelagem apresentada considera as duas entidades de negócio identificadas no banco PostgreSQL: `vendas_vendedor` e `vendas_cliente`.

As tabelas internas do Django, relacionadas à autenticação, às permissões, às sessões e à administração, não fazem parte do modelo de negócio apresentado.

## 2. MER — Modelo Entidade-Relacionamento

### Entidade: Vendedor

Representa os vendedores responsáveis pelo atendimento aos clientes.

| Atributo | Descrição |
|---|---|
| `id_vendedor` | Identificador único do vendedor. |
| `nome_vendedor` | Nome do vendedor. |

**Identificador:** `id_vendedor`.

### Entidade: Cliente

Representa os clientes cadastrados no sistema.

| Atributo | Descrição |
|---|---|
| `id` | Identificador interno do registro. |
| `id_cliente` | Código único do cliente. |
| `razao_social` | Razão social do cliente. |
| `cnpj_normalizado` | CNPJ sem pontuação. |
| `telefone_normalizado` | Telefone tratado. |
| `email` | Endereço eletrônico. |
| `bairro_normalizado` | Bairro padronizado. |
| `cep_normalizado` | CEP sem pontuação. |
| `data_cadastro_normalizado` | Data de cadastro. |
| `vendedor_id` | Referência ao vendedor responsável. |

**Identificador:** `id`.

**Regra de unicidade adicional:** `id_cliente` não pode ser repetido.

### Relacionamento: Vendedor atende Cliente

Um vendedor pode estar associado a vários clientes.

Cada cliente deve estar associado a exatamente um vendedor.

**Cardinalidade:** Vendedor (1) → (N) Cliente.

### Representação visual do MER

```mermaid
flowchart LR
V["VENDEDOR"] ---|"1"| R{"ATENDE"}
R ---|"N"| C["CLIENTE"]
```

## 3. DER — Diagrama Entidade-Relacionamento

O DER representa as tabelas físicas do PostgreSQL, seus atributos e as respectivas chaves.

```mermaid
erDiagram
    VENDAS_VENDEDOR ||--o{ VENDAS_CLIENTE : atende

    VENDAS_VENDEDOR {
        int id_vendedor PK
        varchar nome_vendedor
    }

    VENDAS_CLIENTE {
        int id PK
        varchar id_cliente UK
        varchar razao_social
        varchar cnpj_normalizado
        varchar telefone_normalizado
        varchar email
        varchar bairro_normalizado
        varchar cep_normalizado
        date data_cadastro_normalizado
        int vendedor_id FK
    }
```

### 3.1. Chaves e relacionamento

- **PK de `vendas_vendedor`:** `id_vendedor`.
- **PK de `vendas_cliente`:** `id`.
- **Restrição UNIQUE de `vendas_cliente`:** `id_cliente`.
- **FK de `vendas_cliente`:** `vendedor_id`, que referencia `vendas_vendedor(id_vendedor)`.

### 3.2. Campos obrigatórios

Na tabela `vendas_vendedor`, os campos `id_vendedor` e `nome_vendedor` são obrigatórios.

Na tabela `vendas_cliente`, são obrigatórios `id`, `id_cliente`, `razao_social`, `cnpj_normalizado`, `data_cadastro_normalizado` e `vendedor_id`.

Os demais campos permitem valores nulos.

## 4. Verificação da estrutura

As estruturas foram consultadas diretamente no PostgreSQL em 20/11/2026, utilizando os comandos:

```bash
sudo -u postgres psql -P pager=off -d primora_db -c "\d vendas_cliente"
sudo -u postgres psql -P pager=off -d primora_db -c "\d vendas_vendedor"
```

As consultas confirmaram as chaves primárias, a restrição de unicidade e o relacionamento entre as duas tabelas.

Durante a consulta, o PostgreSQL apresentou um aviso de incompatibilidade entre a versão de *collation* registrada no banco (2.39) e a disponibilizada pelo sistema operacional (2.43).

O aviso não impediu as consultas. Sua correção não foi realizada nesta etapa, para evitar alterações desnecessárias no banco durante a elaboração dos modelos.

## 5. Situação da modelagem

O MER e o DER foram elaborados com base na estrutura das duas tabelas de negócio existentes no banco consultado.

A documentação deverá ser conferida novamente caso sejam acrescentadas novas entidades ou alterados os relacionamentos antes da entrega final.

## 6. Registro da sessão — 20/11/2026

### Atividades realizadas

1. Consulta das 13 tabelas existentes no banco `primora_db`.
2. Identificação das duas tabelas de negócio: `vendas_cliente` e `vendas_vendedor`.
3. Consulta das estruturas das duas tabelas, incluindo atributos, tipos, chaves e restrições.
4. Confirmação do relacionamento de cardinalidade 1:N entre vendedores e clientes.
5. Elaboração do MER conceitual com representação gráfica em Mermaid.
6. Elaboração do DER com atributos, chaves primárias, chave estrangeira e restrição de unicidade.
7. Verificação dos dois diagramas na visualização Markdown do VS Code.
8. Correção da representação gráfica do MER para evitar ligações duplicadas.

### Ocorrência identificada

O PostgreSQL apresentou um aviso de incompatibilidade entre as versões de collation 2.39 e 2.43.

As consultas foram concluídas normalmente. A correção do aviso ficou pendente de avaliação.

### Resultado

MER e DER elaborados e visualizados com sucesso no repositório pessoal.

A modelagem representa as duas tabelas de negócio identificadas no banco consultado. Caso a estrutura do projeto final seja alterada, os modelos deverão ser revisados.