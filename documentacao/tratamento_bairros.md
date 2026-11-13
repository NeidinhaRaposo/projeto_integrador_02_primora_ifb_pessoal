# Tratamento e Padronização dos Bairros
## Projeto Integrador 02 — Primora

### 1. Objetivo

Realizar a padronização das grafias dos bairros presentes no conjunto de dados de clientes, preservando as informações originais e registrando as alterações para fins de auditoria e rastreabilidade.

### 2. Conjunto de dados

O tratamento utiliza o arquivo `02-clientes_distribuidora_vetor.csv`, composto por 47 registros e 11 colunas.

A análise exploratória inicial identificou 25 grafias distintas de bairros, reduzidas a 18 valores distintos quando desconsideradas diferenças de capitalização e acentuação.

Esses resultados estão documentados em `diagnostico_inicial.md`.

### 3. Metodologia

O tratamento foi implementado em Python, utilizando a biblioteca Pandas.

O script `tratamento_dados.py` realiza as seguintes operações:

1. Lê o arquivo CSV original, preservando os campos como texto.
2. Cria uma cópia independente dos dados para tratamento.
3. Define um dicionário com as grafias padronizadas dos bairros.
4. Aplica uma função de padronização à coluna `bairro_informado`.
5. Compara os valores originais e tratados.
6. Identifica os registros efetivamente modificados.
7. Registra as alterações em uma estrutura de auditoria.
8. Exporta os dados tratados e os registros de auditoria para arquivos CSV separados.

### 4. Regras de padronização

As regras foram definidas com base nas inconsistências identificadas durante a análise exploratória.

| Grafias identificadas | Grafia padronizada |
|---|---|
| aguas claras, Águas Claras, Aguas claras, AGUAS CLARAS | Águas Claras |
| Norte (Aguas Claras), Norte (Águas Claras) | Norte (Águas Claras) |
| Sul (Aguas Claras), Sul (Águas Claras) | Sul (Águas Claras) |
| TAGUATINGA, Taguatinga | Taguatinga |
| VICENTE PIRES, Vicente Pires | Vicente Pires |

As localidades Norte (Águas Claras) e Sul (Águas Claras) foram mantidas distintas, preservando as informações específicas de localização.

Os bairros sem correspondência nas regras definidas permanecem com seus valores originais.

O valor ausente identificado na coluna `bairro_informado` também foi preservado.

### 5. Resultados obtidos

A execução do script identificou **13 registros com alterações na grafia dos bairros**.

Foram gerados dois arquivos:

**`dados/tratados/clientes_tratados.csv`**

Contém os 47 registros e as 11 colunas originais, com a padronização dos bairros realizada nesta etapa.

**`dados/tratados/auditoria_tratamento.csv`**

Contém 13 registros de auditoria, distribuídos em cinco colunas:

- `id_cliente`
- `campo_alterado`
- `valor_original`
- `valor_tratado`
- `motivo_alteracao`

Cada registro identifica o cliente, o campo modificado, os valores anterior e posterior e a justificativa da alteração.

### 6. Preservação dos dados originais

O arquivo CSV original não foi sobrescrito.

O tratamento foi realizado em uma cópia independente do DataFrame, permitindo comparar os valores anteriores e posteriores.

Essa abordagem preserva a rastreabilidade das alterações e possibilita futuras verificações.

### 7. Verificações realizadas

Foram realizadas as seguintes conferências:

- Execução do script sem erros.
- Identificação de 13 registros com bairros modificados.
- Geração de 13 registros de auditoria.
- Preservação dos 47 clientes no arquivo tratado.
- Preservação das 11 colunas.
- Conferência dos nomes das colunas.
- Conferência visual dos valores originais e padronizados.
- Conferência da estrutura do arquivo de auditoria.

### 8. Limitações e continuidade

Esta implementação contempla exclusivamente a padronização das grafias dos bairros identificadas no diagnóstico inicial.

Ainda não foram realizados os tratamentos previstos para outros campos, como datas, telefones, CNPJs e CEPs.

A validação externa dos CEPs e sua correspondência com os endereços também permanecem pendentes.

Os arquivos gerados representam, portanto, **uma versão parcial do tratamento dos dados**, que será ampliada nas próximas etapas do projeto.

### 9. Revisão e ampliação da padronização — 13/11/2026

Foi realizada uma revisão das regras de padronização dos bairros, com o objetivo de eliminar variações de grafia ainda presentes no arquivo tratado.

A revisão considerou todas as 47 linhas do conjunto de dados original e identificou 25 grafias distintas preenchidas, além de um registro com bairro ausente.

#### 9.1. Regras atualizadas

As seguintes convenções foram adotadas:

| Variações identificadas | Valor padronizado |
|---|---|
| Aguas claras, aguas claras, Águas Claras, AGUAS CLARAS, Aguas Claras - DF, Águas Claras/DF | Águas Claras |
| Norte (Águas Claras), Norte (Aguas Claras), Águas Claras Norte | Águas Claras Norte |
| Sul (Águas Claras), Sul (Aguas Claras), Águas Claras Sul | Águas Claras Sul |
| TAGUATINGA, Taguatinga, Taguatinga - DF, Taguatinga/DF | Taguatinga |
| taguatinga sul | Taguatinga Sul |
| Vicente Pires, VICENTE PIRES, Vicente Pires - DF, Vte Pires, V. Pires | Vicente Pires |
| guara - df | Guará |
| Guará I | Guará I |
| Guará II | Guará II |

As referências à unidade federativa foram retiradas do campo de bairro quando redundantes, considerando a existência da coluna `uf`.

As distinções geográficas entre Norte, Sul, Guará I e Guará II foram preservadas.

O bairro ausente permaneceu sem preenchimento, evitando a criação de informações não fornecidas na origem.

#### 9.2. Resultados da execução

A execução atualizada de `scripts/tratamento_dados.py` apresentou os seguintes resultados:

- 33 registros com bairros modificados;
- 25 registros com telefones padronizados;
- 24 registros com datas padronizadas;
- 9 registros com CNPJs formatados;
- 91 registros de auditoria gerados.

A conferência da coluna `bairro_informado` no arquivo tratado apresentou:

| Bairro padronizado | Quantidade |
|---|---:|
| Águas Claras | 14 |
| Taguatinga | 8 |
| Vicente Pires | 8 |
| Águas Claras Sul | 4 |
| Águas Claras Norte | 4 |
| Guará II | 3 |
| Taguatinga Sul | 2 |
| Guará I | 2 |
| Guará | 1 |
| Não informado | 1 |
| **Total** | **47** |

#### 9.3. Preservação e rastreabilidade

O arquivo original `dados/02-clientes_distribuidora_vetor.csv` foi preservado.

Os resultados atualizados foram exportados para:

- `dados/tratados/clientes_tratados.csv`
- `dados/tratados/auditoria_tratamento.csv`

As modificações realizadas nos bairros foram registradas na auditoria, permitindo identificar os valores originais, os valores padronizados e os clientes correspondentes.

#### 9.4. Situação da etapa

A revisão das grafias dos bairros foi concluída para os valores presentes no conjunto de dados analisado.

A conclusão desta etapa não representa a validação integral dos endereços. A consistência entre bairros, CEPs e demais informações geográficas será considerada nas verificações específicas de endereços.