# Tratamento e Padronização de Telefones
## Projeto Integrador 02 — Primora

### 1. Objetivo

Padronizar os números de telefone presentes no cadastro de clientes, corrigindo diferenças de formatação e mantendo a integridade dos dados originais.

O procedimento busca facilitar a leitura e a utilização dos telefones, além de registrar as alterações realizadas para garantir a rastreabilidade do tratamento.

### 2. Conjunto de dados

O tratamento utiliza os dados de 47 clientes provenientes do arquivo `02-clientes_distribuidora_vetor.csv`, composto por 11 colunas.

A análise identificou diferentes formatos de telefone:

- Números contendo apenas dígitos.
- Números com código internacional do Brasil (+55).
- Números com DDD entre parênteses.
- Números com espaços e hífens.
- Telefones fixos e celulares.

### 3. Metodologia

A implementação foi realizada em Python, utilizando a biblioteca Pandas.

O script `scripts/tratamento_dados.py`, anteriormente utilizado para a padronização dos bairros, foi ampliado para incluir o tratamento dos telefones.

Foi criada a função `padronizar_telefone()`, responsável por:

1. Preservar valores ausentes.
2. Remover caracteres não numéricos.
3. Remover o código internacional 55 quando identificado em números de 12 ou 13 dígitos.
4. Verificar se o número possui 10 ou 11 dígitos, incluindo o DDD.
5. Aplicar a formatação correspondente ao telefone fixo ou celular.
6. Preservar o valor original quando a quantidade de dígitos não corresponder ao formato esperado.

Os formatos adotados foram:

- Celular: `(61) 97085-5700`
- Telefone fixo: `(61) 3491-1634`

O tratamento foi aplicado exclusivamente à cópia dos dados, preservando o arquivo original.

### 4. Resultados obtidos

A execução do script em 06/11/2026 apresentou os seguintes resultados:

| Resultado | Quantidade |
|---|---:|
| Clientes analisados | 47 |
| Telefones padronizados | 25 |
| Bairros padronizados | 13 |
| Total de alterações registradas na auditoria | 38 |

A padronização anterior dos bairros foi preservada.

As 38 alterações foram registradas com identificação do cliente, campo modificado, valor original, valor tratado e justificativa.

### 5. Arquivos atualizados

**`scripts/tratamento_dados.py`**

Ampliado para realizar a padronização dos telefones e registrar as alterações na auditoria.

**`dados/tratados/clientes_tratados.csv`**

Atualizado com os telefones padronizados, mantendo os 47 clientes e as 11 colunas.

**`dados/tratados/auditoria_tratamento.csv`**

Atualizado com os registros de alterações dos bairros e telefones.

### 6. Preservação dos dados e rastreabilidade

O arquivo original foi preservado.

Os valores anteriores e posteriores ao tratamento foram registrados separadamente na auditoria.

A coluna `campo_alterado` permite identificar se a modificação ocorreu no bairro ou no telefone.

A coluna `motivo_alteracao` registra a justificativa correspondente.

### 7. Testes e verificações

Após a implementação, o script `tratamento_dados.py` foi executado com sucesso no ambiente virtual do projeto individual.

Foram confirmados:

- 47 clientes carregados.
- 11 colunas preservadas.
- Nenhum identificador de cliente duplicado.
- Nenhum telefone ausente.
- Nenhum telefone fora do padrão de formatação definido.
- 25 alterações de telefone registradas.
- 13 alterações de bairro preservadas.
- 38 registros totais de auditoria.

Os arquivos CSV foram gerados sem erros durante a execução.

### 8. Limitações e continuidade

A padronização realizada verifica a estrutura e a apresentação dos números, mas não confirma se as linhas telefônicas existem, estão ativas ou pertencem aos clientes cadastrados.

A função preserva números que não apresentam a quantidade esperada de dígitos, evitando alterações automáticas potencialmente incorretas.

A validação mais detalhada dos dados cadastrais poderá ser realizada em etapas posteriores, conforme os requisitos do projeto.

### 9. Registro da atividade

**Data:** 06/11/2026.

**Atividades desenvolvidas:** implementação da função de padronização dos telefones, aplicação aos dados cadastrais, ampliação da auditoria, execução do script, conferência da integridade dos registros e documentação técnica dos resultados.

### 10. Revisão e validação dos telefones — 13/11/2026

Foi realizada uma nova conferência dos telefones presentes no arquivo `dados/tratados/clientes_tratados.csv`, após a atualização das regras de padronização dos bairros.

#### 10.1. Conferência dos registros

Os 47 telefones foram listados e examinados, considerando os formatos definidos anteriormente:

- Celulares: `(61) 9XXXX-XXXX`
- Telefones fixos: `(61) XXXX-XXXX`

A conferência identificou:

| Resultado | Quantidade |
|---|---:|
| Clientes analisados | 47 |
| Telefones celulares | 35 |
| Telefones fixos | 12 |
| Telefones ausentes | 0 |
| Telefones fora do padrão | 0 |

#### 10.2. Validação automatizada

Foi executada uma verificação utilizando Python, Pandas e expressão regular para identificar telefones que não correspondessem aos formatos estabelecidos.

O resultado apresentado pelo terminal foi:

```text
Telefones fora do padrão: 0
Nenhum encontrado.
```

A validação confirmou que todos os 47 registros atendem ao padrão de formatação definido.

#### 10.3. Auditoria e preservação dos dados

A execução atualizada de `scripts/tratamento_dados.py` registrou 25 modificações de telefones.

O arquivo original permaneceu preservado, e as alterações continuaram registradas em `dados/tratados/auditoria_tratamento.csv`.

A auditoria completa passou a conter 91 registros, considerando também as modificações realizadas em bairros, datas de cadastro e CNPJs.

#### 10.4. Conclusão

A padronização e a validação estrutural dos telefones foram concluídas para os 47 registros analisados.

A verificação não comprova a existência, a atividade ou a titularidade das linhas telefônicas.