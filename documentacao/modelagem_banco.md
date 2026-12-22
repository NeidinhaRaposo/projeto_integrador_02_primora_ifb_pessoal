# Modelo de dados individual

A migração `carteira/migrations/0001_origem_e_carteira.py` cria as cinco entidades de negócio. Os tipos físicos abaixo representam o destino PostgreSQL. O catálogo desse servidor ainda precisa de conferência. Autenticação, tokens e sessões usam tabelas do framework.

## MER

```mermaid
flowchart LR
    V[Vendedor] -->|"atende de zero a muitos"| C[Cliente]
    O[Cliente original] -.->|"mesmo código quando importado"| C
    O -.->|"zero ou mais mudanças"| A[Auditoria]
    O -.->|"zero ou mais alertas"| I[Inconsistência]
```

Cada cliente possui exatamente um responsável. Os traços descontínuos representam associações pelo código da origem. Clientes cadastrados pela API podem não possuir um original. Um cadastro removido pode deixar evidências históricas. Somente a relação vendedor–cliente possui chave estrangeira.

## DER

```mermaid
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

PK é chave primária, FK é estrangeira e UK indica unicidade. Os comprimentos aparecem nos atributos varchar. Somente os campos marcados admitem nulo. O código textual identifica a ficha na API e na base. A exclusão do vendedor vinculado é restrita por RESTRICT. A chave geográfica é recalculada em Cliente.save e não é pública. As edições de bairro devem passar pelo método save. Alterações em massa com update não o executam.

O modelo da aplicação tem 30 colunas nas cinco tabelas. Na tabela histórica de auditoria, a data é a da gravação. A sugestão de bairro de uma inconsistência é evidência de comparação e não altera a ficha. Não usar as tabelas de outros projetos para esta migração.
