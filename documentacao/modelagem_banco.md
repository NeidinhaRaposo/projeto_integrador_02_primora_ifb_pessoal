# 🌷 Modelo de dados da carteira

[Voltar ao README](../README.md#modelagem) · [Fluxo de integração](integracao_estagio.md) · [Validação em PostgreSQL](retomada_postgresql.md)

A migração `carteira/migrations/0001_origem_e_carteira.py` cria as cinco entidades de negócio. Os tipos físicos abaixo representam o destino PostgreSQL. Autenticação, tokens e sessões usam tabelas do framework.

## MER

### Modelo entidade-relacionamento

[![MER da carteira comercial e da trilha do ETL](visual/mer.svg)](visual/mer.svg)

Cada vendedor pode atender vários clientes. Cada cliente tem um responsável. As linhas tracejadas indicam correspondência pelo código de origem. Clientes cadastrados pela API podem não possuir um original. Uma exclusão pode deixar evidências históricas. Somente a relação vendedor–cliente possui chave estrangeira.

<details>
<summary>Consultar a definição do MER em Mermaid</summary>

```text
flowchart LR
    V[Vendedor] -->|"atende de zero a muitos"| C[Cliente]
    O[Cliente original] -.->|"mesmo código quando importado"| C
    O -.->|"zero ou mais mudanças"| A[Auditoria]
    O -.->|"zero ou mais alertas"| I[Inconsistência]
```

</details>

---

## DER

### Diagrama entidade-relacionamento

[![DER do esquema individual previsto para PostgreSQL](visual/der.svg)](visual/der.svg)

| Símbolo | Significado |
|---|---|
| PK | Chave primária da tabela |
| FK | Chave estrangeira que vincula a ficha a um vendedor |
| UK | Código único no conjunto de originais |
| `*` | Campo que admite valor nulo |

<details>
<summary>Consultar a definição do DER em Mermaid</summary>

```text
erDiagram
    carteira_vendedor ||--o{ carteira_cliente : atende
    carteira_vendedor {
        bigint id_vendedor PK
        varchar nome_vendedor "150"
    }
    carteira_cliente {
        varchar id_cliente PK "20"
        bigint vendedor_id FK
        varchar razao_social "255"
        date data_cadastro_normalizado
        varchar cnpj_normalizado "14, índice"
        varchar email "254, nulo"
        varchar telefone_normalizado "32, nulo"
        varchar cep_normalizado "8, nulo"
        varchar bairro_normalizado "160, nulo"
        text chave_bairro "interna"
    }
    carteira_clienteoriginal {
        bigint id PK
        varchar id_cliente UK "20"
        jsonb dados_originais
        timestamptz data_importacao
    }
    carteira_auditoria {
        bigint id PK
        varchar id_cliente "20, índice"
        varchar campo_alterado "64"
        text motivo_alteracao
        text valor_original "nulo"
        text valor_tratado "nulo"
        timestamptz data_registro "nulo"
    }
    carteira_inconsistencia {
        bigint id PK
        varchar id_cliente "20, índice"
        varchar campo "100"
        text valor_original "nulo"
        text valor_tratado "nulo"
        text tipo_inconsistencia
        timestamptz data_registro
    }
```

</details>

### Regras de integridade

- O código textual identifica a ficha do cliente na API e no banco. A exclusão de um vendedor com clientes é restrita por `RESTRICT`.
- A chave geográfica é recalculada em `Cliente.save` e não é pública. Edições de bairro precisam passar por esse método. Alterações em massa com `update` não o executam.
- As cinco tabelas totalizam 30 colunas. Os números em `varchar` indicam comprimentos máximos. A tabela de auditoria registra a data de gravação.
- Uma sugestão de bairro no histórico de inconsistências preserva a referência de comparação. Ela não altera a ficha automaticamente.

A aplicação individual exige base dedicada. O [ensaio no Ubuntu](validacao_ubuntu.md) conferiu as cinco tabelas, os nomes das 30 colunas e a chave estrangeira do vendedor no catálogo PostgreSQL.
