# Consulta e Validação de CEPs
## Projeto Integrador 02 — Primora

### 1. Objetivo

Realizar a análise dos CEPs presentes no conjunto de dados de clientes, consultar os códigos válidos por meio de uma API externa e comparar os bairros informados com os dados retornados.

O procedimento busca identificar inconsistências cadastrais, preservar as informações originais e produzir registros de auditoria que permitam acompanhar os resultados das verificações.

### 2. Conjunto de dados

A análise utiliza os dados de 47 clientes, provenientes do arquivo `02-clientes_distribuidora_vetor.csv`.

Nesta etapa, foram utilizados os dados já tratados e os CEPs identificados durante a análise exploratória.

A ampliação do script `analise_inicial.py` permitiu examinar:

- Frequência de ocorrência dos CEPs.
- CEPs repetidos entre diferentes clientes.
- CEPs preenchidos exclusivamente com zeros.
- Quantidade de CEPs válidos e distintos para consulta.

Foram identificados **14 CEPs válidos e distintos**, utilizados na consulta externa.

### 3. Metodologia

A implementação foi realizada em Python, utilizando as bibliotecas Pandas e Requests.

O trabalho envolveu três scripts:

**`scripts/analise_inicial.py`**

Ampliado para apresentar informações sobre frequência, repetição e validade dos CEPs.

**`scripts/consulta_cep.py`**

Responsável por consultar os 14 CEPs distintos por meio da API ViaCEP e registrar os resultados em arquivo CSV.

**`scripts/comparar_enderecos.py`**

Responsável por cruzar os resultados das consultas com os dados dos 47 clientes, comparar os bairros informados com os retornados pela API e classificar as situações identificadas.

As dependências utilizadas no ambiente Python foram registradas no arquivo `requirements.txt`.

### 4. Consulta e comparação dos endereços

A consulta externa foi realizada com 14 CEPs distintos.

Os resultados foram:

| Resultado da consulta | Quantidade |
|---|---:|
| CEPs encontrados | 12 |
| CEPs não encontrados | 2 |
| Total de CEPs consultados | 14 |

Após o cruzamento dos dados, os 47 clientes foram classificados conforme a situação de seus CEPs:

| Situação do CEP | Clientes |
|---|---:|
| CEP encontrado | 28 |
| CEP ausente | 13 |
| CEP inválido | 3 |
| CEP não encontrado | 3 |
| **Total** | **47** |

A quantidade de clientes com CEP não encontrado é diferente da quantidade de CEPs distintos não encontrados porque um mesmo CEP pode aparecer em mais de um cadastro.

### 5. Resultados obtidos

A comparação identificou **25 registros com diferenças de escrita entre o bairro informado e o bairro retornado pela API**.

A classificação inicial dos 47 clientes apresentou os seguintes resultados:

| Classificação | Quantidade |
|---|---:|
| `verificar_nomenclatura_ou_detalhamento` | 19 |
| `endereco_nao_verificado` | 19 |
| `sem_divergencia_textual` | 3 |
| `possivel_conflito_localizacao` | 3 |
| `verificar_regiao_areal` | 3 |
| **Total** | **47** |

Os 19 registros classificados como `endereco_nao_verificado` correspondem a:

- 13 clientes com CEP ausente.
- 3 clientes com CEP inválido.
- 3 clientes com CEP não encontrado.

Foram identificados três casos de possível conflito de localização:

| Cliente | CEP | Bairro informado | Bairro retornado |
|---|---|---|---|
| CLI0002 | 72140-010 | Sul (Águas Claras) | Taguatinga Norte |
| CLI0021 | 72140-010 | taguatinga sul | Taguatinga Norte |
| CLI0036 | 72130-010 | taguatinga sul | Taguatinga Norte |

Esses casos foram sinalizados para análise, sem alteração automática do endereço cadastrado.

### 6. Arquivos gerados

**`dados/tratados/validacao_ceps.csv`**

Registra os resultados das consultas realizadas à API ViaCEP, contemplando os 14 CEPs distintos.

**`dados/tratados/auditoria_enderecos.csv`**

Contém os 47 registros de clientes e oito colunas:

- `id_cliente`
- `cep`
- `bairro_informado`
- `cep_consultado`
- `bairro`
- `situacao_cep`
- `analise_bairro`
- `motivo_analise`

O arquivo permite identificar a situação do CEP, comparar as informações de bairro e consultar a justificativa atribuída a cada registro.

### 7. Preservação dos dados e rastreabilidade

Os dados originais foram preservados.

As consultas externas e as comparações foram registradas em arquivos separados, sem substituir automaticamente os bairros informados pelos clientes.

A classificação dos resultados permite distinguir diferenças de nomenclatura, endereços que não puderam ser verificados e possíveis conflitos de localização.

Cada registro da auditoria possui um campo de justificativa, permitindo compreender o motivo da classificação.

### 8. Verificações realizadas

Foram realizadas as seguintes conferências:

- Verificação de sintaxe dos três scripts Python.
- Execução do script de comparação de endereços.
- Confirmação dos 47 clientes após o cruzamento.
- Confirmação dos 14 CEPs distintos consultados.
- Conferência das quatro situações de CEP.
- Conferência das cinco classificações de bairro.
- Identificação dos três possíveis conflitos de localização.
- Verificação da ausência de identificadores de clientes duplicados na auditoria.
- Verificação do preenchimento das justificativas de análise.
- Geração do arquivo `auditoria_enderecos.csv` com 47 registros.
- Transferência dos seis arquivos modificados ou criados para o repositório oficial.
- Instalação das dependências no ambiente virtual do projeto oficial.
- Execução bem-sucedida de `scripts/comparar_enderecos.py` no projeto oficial, reproduzindo os resultados obtidos anteriormente.

### 9. Limitações e continuidade

A consulta ao ViaCEP permite comparar informações cadastrais com uma fonte externa, mas não comprova, isoladamente, que o endereço informado pelo cliente esteja correto ou incorreto.

Diferenças de nomenclatura podem decorrer de abreviações, detalhamento de regiões administrativas ou formas distintas de identificar uma mesma localidade.

Os registros classificados como possíveis conflitos de localização e os casos relacionados à região do Areal exigem análise adicional antes de qualquer correção.

Os resultados desta etapa constituem uma **auditoria inicial de CEPs e bairros**, não uma validação definitiva dos endereços.

O tratamento dos demais campos cadastrais permanece para as próximas etapas do projeto.

### 10. Registro da atividade

**Data:** 30/10/2026.

**Atividades desenvolvidas:** ampliação da análise exploratória dos CEPs, implementação das consultas à API ViaCEP, cruzamento dos dados, classificação das divergências, geração dos arquivos de auditoria, registro das dependências e validação da execução no repositório oficial.

## Atualização de 09/11/2026

### Integração da função de validação com o ViaCEP

A função `consultar_cep()`, localizada em `scripts/consulta_cep.py`, foi atualizada para realizar consultas externas por meio da função `consultar_viacep()`.

Anteriormente, os CEPs com oito dígitos recebiam o status `pendente`. Após a alteração, os CEPs válidos são encaminhados à API ViaCEP.

### Testes realizados

- CEP válido `71900-100`: consulta realizada com sucesso.
- CEP inválido `00000-000`: rejeitado.
- CEP incompleto `71900`: rejeitado.
- CEPs distintos consultados: 14.
- CEPs encontrados: 12.
- CEPs não encontrados: 2.

O arquivo `dados/tratados/validacao_ceps.csv` foi atualizado com os resultados das consultas.

O CSV original dos clientes permanece inalterado.

### Revisão da auditoria de endereços — 13/11/2026

Após a ampliação da padronização dos bairros, foi executado novamente o script `scripts/comparar_enderecos.py`, utilizando o arquivo atualizado `dados/tratados/clientes_tratados.csv` e os resultados previamente armazenados em `dados/tratados/validacao_ceps.csv`.

A execução regenerou o arquivo `dados/tratados/auditoria_enderecos.csv`, contemplando os 47 clientes.

**Resultados da execução:**

- Clientes analisados: 47.
- CEPs distintos presentes na base de consultas: 15.
- Clientes com CEP encontrado: 28.
- Clientes sem CEP: 13.
- Clientes com CEP inválido: 3.
- Clientes com CEP não encontrado: 3.
- Diferenças textuais entre bairros: 28.

**Classificação inicial dos bairros:**

- Verificar nomenclatura ou detalhamento: 22.
- Endereço não verificado: 19.
- Possível conflito de localização: 3.
- Verificar região Areal: 3.

**Possíveis conflitos identificados:**

- CLI0002: Águas Claras Sul × Taguatinga Norte.
- CLI0021: Taguatinga Sul × Taguatinga Norte.
- CLI0036: Taguatinga Sul × Taguatinga Norte.

As diferenças foram registradas para análise, sem substituição automática dos bairros informados ou dos CEPs cadastrados.

A atualização preservou os dados originais e utilizou os resultados já existentes das consultas ao ViaCEP, sem necessidade de novas requisições à API.

**Resultado:** auditoria de endereços regenerada com sucesso, mantendo 47 registros e refletindo a padronização de bairros realizada em 13/11/2026.
