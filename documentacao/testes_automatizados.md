# Testes Automatizados — Projeto Primora

**Data:** 20/11/2026  
**Responsável:** Neidiman Raposo Lima  
**Repositório:** projeto_integrador_02_primora_ifb_pessoal

## 1. Objetivo

Validar automaticamente as funções de padronização dos dados de clientes, verificando os resultados esperados para diferentes entradas, incluindo valores ausentes e formatos inválidos.

Os testes foram desenvolvidos com a biblioteca `unittest`, do Python.

## 2. Testes de padronização de bairros

**Função:** `padronizar_bairro()`

Foram realizados quatro testes:

1. Conversão de `vte pires` para `Vicente Pires`.
2. Conversão de `aguas claras - df` para `Águas Claras`.
3. Preservação de um bairro não cadastrado no dicionário.
4. Preservação de valores ausentes (`None`).

**Resultado:** 4 testes aprovados.

## 3. Testes de padronização de telefones

**Função:** `padronizar_telefone()`

Foram realizados cinco testes:

1. Formatação de número celular.
2. Formatação de celular com código internacional `+55`.
3. Formatação de telefone fixo.
4. Preservação de número com quantidade inválida de dígitos.
5. Preservação de valores ausentes (`None`).

**Resultado:** 5 testes aprovados.

## 4. Testes de padronização de datas

**Função:** `padronizar_data()`

Foram realizados sete testes:

1. Conversão de data com barras.
2. Conversão de data com hífens.
3. Conversão de data com mês escrito em inglês.
4. Preservação de data já padronizada.
5. Preservação de data inválida.
6. Preservação de valores ausentes (`None`).
7. Preservação de string vazia.

**Resultado:** 7 testes aprovados.

## 5. Testes de padronização de CNPJs

**Função:** `padronizar_cnpj()`

Foram realizados cinco testes:

1. Aplicação da máscara em CNPJ com 14 dígitos.
2. Preservação de CNPJ já formatado.
3. Correção da apresentação de CNPJ com pontuação diferente.
4. Preservação de valor com quantidade inválida de dígitos.
5. Preservação de valores ausentes (`None`).

**Resultado:** 5 testes aprovados.

**Observação:** os testes verificam a formatação dos CNPJs, não a validade dos dígitos verificadores.

## 6. Execução dos testes

Comando utilizado:

```bash
python -m unittest discover -s testes -p "test_*.py" -v
```

### Histórico de execução

| Etapa | Testes executados | Resultado |
|---|---:|---|
| Bairros | 4 | Aprovados |
| Bairros e telefones | 9 | Aprovados |
| Bairros, telefones e datas | 16 | Aprovados |
| Bairros, telefones, datas e CNPJs | 21 | Aprovados |

### Resultado final

```text
Ran 21 tests in 0.008s

OK
```

**Total:** 21 testes automatizados aprovados, sem falhas.

## 7. Observações sobre a execução

A importação do módulo `scripts.tratamento_dados` também executou o processamento dos dados, gerando os seguintes resultados:

| Operação | Quantidade |
|---|---:|
| Bairros padronizados | 33 |
| Telefones padronizados | 25 |
| Datas padronizadas | 24 |
| CNPJs padronizados | 9 |
| Registros de auditoria | 91 |
| Inconsistências de e-mail identificadas | 14 |

Os arquivos CSV de dados tratados e auditoria foram gerados novamente durante a execução.

Essas quantidades representam o processamento do conjunto de dados, não o número de testes automatizados.

## 8. Organização dos arquivos

Os 21 testes foram inicialmente implementados em:

`testes/test_tratamento_dados.py`

Está prevista a separação por funcionalidade:

```text
testes/
├── test_bairros.py
├── test_telefones.py
├── test_datas.py
└── test_cnpjs.py
```

A reorganização deverá preservar todos os testes aprovados e ser seguida de uma nova execução para confirmar que nenhum teste foi perdido.

## 9. Reorganização concluída — 20/11/2026

Os 21 testes automatizados foram separados em quatro arquivos, conforme a funcionalidade:

| Arquivo | Quantidade de testes |
|---|---:|
| `testes/test_bairros.py` | 4 |
| `testes/test_telefones.py` | 5 |
| `testes/test_datas.py` | 7 |
| `testes/test_cnpjs.py` | 5 |
| **Total** | **21** |

Cada arquivo foi executado individualmente, com todos os testes aprovados.

Durante a reorganização, a execução geral identificou 42 testes, pois o arquivo original `test_tratamento_dados.py` ainda continha os mesmos 21 testes.

Após a confirmação de que os quatro novos arquivos funcionavam corretamente, o arquivo original foi excluído para eliminar a duplicação.

### Validação final

Comando executado:

`python -m unittest discover -s testes -p "test_*.py" -v`

Resultado:

```text
Ran 21 tests

OK
```

**Conclusão:** reorganização concluída com sucesso, mantendo os 21 testes automatizados, sem duplicações ou falhas.

## 10. Testes automatizados de consulta e validação de CEPs

**Data:** 21/11/2026  
**Arquivo:** `testes/test_ceps.py`  
**Módulo testado:** `scripts/consulta_cep.py`

### 10.1. Objetivo

Validar o funcionamento das rotinas de consulta e validação de CEPs, utilizando simulações de respostas da API ViaCEP para evitar dependência de conexão com a internet durante os testes.

### 10.2. Testes implementados

Foram criados cinco testes automatizados:

1. `test_cep_incompleto`: verifica a rejeição de CEPs com menos de oito dígitos.
2. `test_cep_zerado`: verifica a rejeição de CEPs compostos exclusivamente por zeros.
3. `test_cep_valido`: verifica a remoção da pontuação e o encaminhamento do CEP normalizado para consulta.
4. `test_cep_nao_encontrado`: simula uma resposta da API indicando que o CEP não foi encontrado.
5. `test_cep_encontrado`: simula uma consulta bem-sucedida e verifica os dados retornados.

### 10.3. Execução

Comando utilizado:

`python -m unittest testes.test_ceps -v`

**Resultado:** 5 testes executados, todos aprovados.

**Tempo de execução:** 0,003 segundo.

### 10.4. Resultado geral

O projeto passa a contar com **26 testes automatizados aprovados**, distribuídos entre as funcionalidades de bairros, telefones, datas, CNPJs e CEPs.

As respostas da API foram simuladas utilizando `unittest.mock`, sem realizar requisições externas durante a execução dos testes.

### 10.5. Conclusão

Os cinco cenários testados apresentaram os resultados esperados. A implementação dos testes foi concluída sem necessidade de alterações no módulo original de consulta de CEPs.

