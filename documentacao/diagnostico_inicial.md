# Diagnóstico Inicial dos Dados
## Projeto Integrador 02 — Primora

### 1. Objetivo

Realizar uma análise exploratória do arquivo `02-clientes_distribuidora_vetor.csv`, identificando características dos dados, inconsistências, valores ausentes, duplicidades e diferenças de formatação.

Esta etapa tem caráter diagnóstico. O arquivo original é preservado, sem exclusão ou alteração de registros.

### 2. Ferramentas e metodologia

A análise foi desenvolvida em Python, utilizando a biblioteca Pandas para leitura e investigação dos dados.

O script responsável pelas verificações é `scripts/analise_inicial.py`.

O arquivo CSV foi carregado com separador `;` e parâmetro `dtype=str`, preservando os campos como texto, inclusive zeros à esquerda.

### 3. Características do conjunto de dados

O arquivo contém **47 registros e 11 colunas**:

- `id_cliente`
- `razao_social`
- `cnpj`
- `telefone`
- `email`
- `bairro_informado`
- `cep`
- `cidade`
- `uf`
- `data_cadastro`
- `vendedor_responsavel`

### 4. Resultados das verificações

#### 4.1. Valores ausentes

Foram identificados:

- **13 CEPs ausentes**.
- **1 bairro não informado**.
- Nenhum valor ausente nas demais colunas.

#### 4.2. Identificadores dos clientes

Não foram encontrados IDs de clientes duplicados.

#### 4.3. Razões sociais

Foram identificadas 47 razões sociais distintas.

Não foram encontradas duplicidades após a comparação sem diferenciação entre letras maiúsculas e minúsculas.

#### 4.4. CNPJs

Os 47 CNPJs possuem 14 dígitos após a remoção dos caracteres de formatação.

Quanto à apresentação original:

- 38 CNPJs utilizam a máscara tradicional.
- 9 CNPJs apresentam somente números.
- Nenhum CNPJ utiliza outro formato.

Não foram identificados CNPJs duplicados após a remoção da pontuação.

Entretanto, **todos os 47 CNPJs falharam na validação matemática dos dígitos verificadores**.

A origem dessa inconsistência não foi confirmada. Não é possível afirmar, apenas com esses resultados, que os CNPJs sejam fictícios.

#### 4.5. Telefones

A distribuição dos telefones, após a remoção dos caracteres de formatação, foi:

| Quantidade de dígitos | Registros |
|---|---:|
| 10 | 14 |
| 11 | 21 |
| 13 | 12 |

Não foram encontrados telefones duplicados.

Todos os 47 telefones passaram na verificação estrutural básica implementada no script.

Essa verificação não confirma a existência, a titularidade ou a situação ativa dos números.

#### 4.6. E-mails

Os 47 endereços passaram na verificação básica de estrutura.

Foi identificado um endereço compartilhado por quatro clientes:

`contato@distribuidor.com.br`

Registros envolvidos: `CLI0007`, `CLI0021`, `CLI0031` e `CLI0039`.

Isso corresponde a três ocorrências duplicadas além da primeira.

O compartilhamento de um endereço eletrônico não comprova, isoladamente, um erro cadastral.

#### 4.7. CEPs

Foram identificados:

- 13 CEPs ausentes.
- 34 CEPs preenchidos.
- Todos os 34 CEPs preenchidos possuem oito dígitos.
- Nenhum CEP preenchido apresenta comprimento incorreto.

A existência dos CEPs e sua correspondência com os endereços ainda não foram verificadas por consulta externa.

#### 4.8. Bairros

Foram identificadas diferenças de capitalização e acentuação nos nomes dos bairros.

A quantidade de valores distintos variou conforme o critério de comparação:

| Critério | Quantidade |
|---|---:|
| Grafias originais | 25 |
| Ignorando maiúsculas e minúsculas | 21 |
| Ignorando também acentos | 18 |

Entre os grupos com variações estão Águas Claras, Norte (Águas Claras), Sul (Águas Claras), Taguatinga e Vicente Pires.

Essas diferenças indicam necessidade de padronização, preservando a grafia adequada dos nomes.

#### 4.9. Cidade e UF

Todos os 47 registros apresentam:

- Cidade: Brasília.
- UF: DF.

Não foram identificadas divergências nesses campos.

#### 4.10. Datas de cadastro

Foram encontrados quatro padrões:

| Formato | Registros |
|---|---:|
| `AAAA-MM-DD` | 23 |
| `DD/MM/AAAA` | 9 |
| `DD-MM-AAAA` | 7 |
| Mês abreviado, dia e ano | 8 |
| **Total** | **47** |

Todas as 47 datas foram reconhecidas como válidas no calendário.

Não foram identificadas datas futuras.

A principal inconsistência observada é a utilização de formatos diferentes para representar as datas.

#### 4.11. Vendedores responsáveis

Foram identificados cinco vendedores:

| Vendedor | Clientes |
|---|---:|
| Camila Torres | 14 |
| Diego Martins | 11 |
| Bruno Almeida | 10 |
| Juliana Reis | 9 |
| Rafael Souza | 3 |
| **Total** | **47** |

Não foram identificadas diferenças de capitalização que alterassem a quantidade de vendedores distintos.

#### 4.12. Espaços nas extremidades

A verificação das 11 colunas não identificou valores com espaços desnecessários no início ou no final.

### 5. Principais inconsistências identificadas

A análise apontou os seguintes aspectos que exigem atenção nas próximas etapas:

1. Ausência de 13 CEPs.
2. Ausência de um bairro informado.
3. CNPJs matematicamente inválidos nos 47 registros.
4. Diferenças de formatação dos CNPJs.
5. Variações de capitalização e acentuação dos bairros.
6. Utilização de quatro formatos de datas.
7. Compartilhamento de um endereço de e-mail entre quatro clientes.

### 6. Encaminhamentos para as próximas etapas

Os resultados servirão de referência para o tratamento e a auditoria dos dados.

As próximas etapas deverão considerar:

- Padronização dos campos que apresentam diferenças de formatação.
- Investigação dos CEPs ausentes e validação dos CEPs preenchidos por meio da integração prevista com a API dos Correios.
- Preservação dos CNPJs originais, com sinalização das falhas de validação.
- Registro das alterações e dos motivos correspondentes, garantindo rastreabilidade.
- Preservação do arquivo original e geração das saídas de dados tratados e auditoria.

### 7. Conclusão

A análise exploratória permitiu caracterizar o conjunto de dados e identificar inconsistências relevantes para o processo de tratamento.

As verificações foram realizadas sem modificar o CSV original.

Os resultados constituem a base para as próximas etapas do Projeto Integrador Primora, especialmente a padronização, a validação complementar e a geração de registros de auditoria.