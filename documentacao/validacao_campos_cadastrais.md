# Validação dos Campos Cadastrais
## Projeto Integrador 02 — Primora

### 1. Objetivo

Verificar a integridade e a consistência dos campos cadastrais que não exigiram alterações durante a etapa de tratamento dos dados.

Os campos analisados foram:

- `id_cliente`
- `razao_social`
- `cidade`
- `uf`
- `vendedor_responsavel`

### 2. Base de dados

**Arquivo analisado:** `dados/tratados/clientes_tratados.csv`

**Arquivo original:** `dados/02-clientes_distribuidora_vetor.csv`

**Total de registros:** 47 clientes.

**Data da validação:** 13/11/2026.

As verificações foram realizadas com Python e Pandas, utilizando consultas ao arquivo CSV tratado.

### 3. Validação dos identificadores

Foi analisada a coluna `id_cliente`, verificando:

- Quantidade de registros.
- Existência de valores ausentes.
- Duplicidade de identificadores.
- Conformidade com o padrão `CLI` seguido de quatro dígitos.

**Resultados:**

| Critério | Resultado |
|---|---:|
| Identificadores analisados | 47 |
| Identificadores ausentes | 0 |
| Identificadores duplicados | 0 |
| Identificadores fora do padrão | 0 |

Todos os identificadores atenderam aos critérios verificados.

Não foram realizadas alterações.

### 4. Validação das razões sociais

Foi analisada a coluna `razao_social`, verificando a presença de valores ausentes e possíveis duplicidades.

A comparação para identificação de duplicidades considerou a remoção de espaços nas extremidades e a comparação sem distinção entre letras maiúsculas e minúsculas.

**Resultados:**

| Critério | Resultado |
|---|---:|
| Razões sociais analisadas | 47 |
| Razões sociais ausentes | 0 |
| Razões sociais duplicadas | 0 |

Nenhuma razão social foi modificada.

A verificação não comprova a correspondência dos nomes com registros oficiais de pessoas jurídicas.

### 5. Validação das cidades

Foi analisada a coluna `cidade`, utilizando a contagem dos valores encontrados.

**Resultados:**

| Cidade | Quantidade |
|---|---:|
| Brasília | 47 |

Todos os registros apresentaram o mesmo valor.

Não foram identificados valores ausentes ou variações de grafia.

### 6. Validação das unidades federativas

Foi analisada a coluna `uf`, utilizando a contagem dos valores encontrados.

**Resultados:**

| UF | Quantidade |
|---|---:|
| DF | 47 |

Todos os registros apresentaram a sigla `DF`.

Não foram identificados valores ausentes ou variações de grafia.

### 7. Validação dos vendedores responsáveis

Foi analisada a coluna `vendedor_responsavel`, verificando os valores distintos, suas frequências e a presença de valores ausentes.

**Resultados:**

| Vendedor responsável | Clientes |
|---|---:|
| Camila Torres | 14 |
| Diego Martins | 11 |
| Bruno Almeida | 10 |
| Juliana Reis | 9 |
| Rafael Souza | 3 |
| **Total** | **47** |

Foram identificados cinco vendedores distintos, sem valores ausentes.

Nenhuma alteração foi necessária com base nos critérios verificados.

A análise não comprova a existência de cadastro correspondente para cada vendedor em uma tabela independente.

### 8. Preservação dos dados

As verificações realizadas nesta etapa foram exclusivamente diagnósticas.

Nenhum dos cinco campos analisados foi modificado.

Os dados originais foram preservados.

### 9. Limitações

As verificações não substituem:

- A validação dos identificadores durante a integração com o banco de dados.
- A conferência das razões sociais em fontes oficiais.
- A confirmação da localização geográfica de cada cliente.
- A verificação da existência dos vendedores em uma tabela própria.
- A implementação de restrições de integridade e relacionamentos no PostgreSQL.

Essas verificações deverão ser consideradas durante a integração e os testes do sistema.

### 10. Conclusão

Em 13/11/2026, foram analisados os cinco campos cadastrais dos 47 clientes.

Não foram identificadas inconsistências nos critérios efetivamente testados.

Não houve necessidade de alterações nos valores desses campos.

A documentação registra os resultados da análise e as limitações que deverão ser observadas nas próximas etapas do Projeto Primora.