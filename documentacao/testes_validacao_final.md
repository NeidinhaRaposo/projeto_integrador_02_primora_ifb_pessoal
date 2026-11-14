# 🧪 Testes e Validação Final — Tratamento de Dados

**Projeto:** Primora — Projeto Integrador 02  
**Data:** 14/11/2026  
**Responsável:** Neidiman Raposo Lima  
**Etapa:** Conferência dos scripts de tratamento e auditoria cadastral

## 1. Objetivo

Verificar a execução dos scripts Python responsáveis pela análise, padronização, validação e auditoria dos dados cadastrais.

Os testes foram realizados no ambiente virtual do projeto, utilizando o terminal integrado do VS Code.

## 2. Scripts executados

| Script | Resultado |
|---|---|
| `analise_inicial.py` | Executado sem erros |
| `tratamento_dados.py` | Executado sem erros |
| `consulta_cep.py` | Executado sem erros |
| `validar_cnpjs.py` | Executado sem erros |
| `comparar_enderecos.py` | Executado sem erros |

## 3. Resultados do tratamento

Foram analisados 47 clientes e 11 campos cadastrais.

| Operação | Quantidade |
|---|---:|
| Bairros padronizados | 33 |
| Telefones padronizados | 25 |
| Datas padronizadas | 24 |
| CNPJs formatados | 9 |
| **Transformações auditadas** | **91** |
| Ocorrências na auditoria de e-mails | 14 |

Os arquivos `clientes_tratados.csv`, `auditoria_tratamento.csv` e `auditoria_emails.csv` foram gerados com sucesso.

## 4. Validação de CNPJs

- Clientes analisados: 47.
- CNPJs com 14 dígitos: 47.
- CNPJs matematicamente válidos: 0.
- CNPJs matematicamente inválidos: 47.
- CNPJs fora do formato: 0.

A formatação dos CNPJs foi padronizada, mas os valores originais não foram substituídos por números fictícios.

## 5. Validação de CEPs

Foram registrados 15 resultados distintos:

| Situação | Quantidade |
|---|---:|
| Encontrados | 12 |
| Não encontrados | 2 |
| Inválidos | 1 |
| **Total** | **15** |

O arquivo `validacao_ceps.csv` foi gerado novamente durante os testes.

## 6. Auditoria de endereços

- Clientes carregados: 47.
- Clientes com CEP encontrado: 28.
- Clientes sem CEP: 13.
- Clientes com CEP inválido: 3.
- Clientes com CEP não encontrado: 3.
- Diferenças de escrita nos bairros: 28.
- Possíveis conflitos de localização: 3.

Os possíveis conflitos foram identificados nos registros `CLI0002`, `CLI0021` e `CLI0036`.

Nenhuma alteração automática foi realizada nos bairros com divergências de localização.

## 7. Atualização dos logradouros

Após a nova execução de `consulta_cep.py`, o Git identificou seis alterações no arquivo `dados/tratados/validacao_ceps.csv`.

| CEP | Valor anterior | Valor atualizado |
|---|---|---|
| 71950000 | Quadra QS 1 | QS 1 |
| 72006400 | Rua Rua 6 | Rua 6 |
| 72006530 | Rua Rua 6 Chácara 259 | Rua 6 Chácara 259 |
| 72110010 | Quadra QNA 1 | QNA 1 |
| 72130010 | Quadra QNG 1 | QNG 1 |
| 72140010 | Quadra QNJ 1 | QNJ 1 |

As alterações foram identificadas por meio do comando `git diff`.

Os CEPs, bairros, cidades, unidades federativas e estados das consultas permaneceram inalterados.

Os novos valores foram preservados conforme retornados na execução mais recente da consulta ao ViaCEP.

## 8. Análise inicial da base

A análise dos dados originais confirmou:

- 47 registros e 11 colunas.
- Nenhum identificador de cliente duplicado.
- Nenhum CNPJ duplicado.
- Nenhum telefone duplicado.
- 13 registros sem CEP.
- 3 registros com CEP zerado.
- 5 vendedores distintos.
- Nenhuma data inválida ou futura.
- Nenhuma razão social duplicada.

A análise inicial utiliza os dados originais, portanto pode apresentar formatos que posteriormente são padronizados pelo script de tratamento.

## 9. Conclusão

Os cinco scripts foram executados até o final, sem erros apresentados no terminal.

Os resultados observados foram compatíveis com as quantidades registradas nas etapas anteriores do projeto.

A execução dos scripts foi validada nesta sessão. A conferência final da consistência dos arquivos CSV e os testes de integração com os demais componentes do projeto permanecem como etapas posteriores.

**Situação:** testes de execução concluídos; conferência final dos arquivos pendente.

## Padronização dos arquivos CSV — 14/11/2026

Foi identificada uma diferença no separador utilizado pelo arquivo
`validacao_ceps.csv`, que empregava vírgula, enquanto os demais
arquivos tratados utilizavam ponto e vírgula.

O script `scripts/consulta_cep.py` foi ajustado para utilizar
`sep=";"` na exportação dos resultados.

Após a alteração, o script foi executado novamente, gerando
15 registros de validação de CEPs, sem erros de execução.

A conferência do cabeçalho confirmou a utilização de ponto e vírgula,
estabelecendo um padrão único para os cinco arquivos CSV da pasta
`dados/tratados`.

## Correção da integração entre scripts — 14/11/2026

Durante a revisão das dependências entre os scripts, foi identificado
que `comparar_enderecos.py` ainda utilizava o separador padrão do
Pandas para ler `validacao_ceps.csv`.

A leitura foi corrigida com `sep=";"`, acompanhando a padronização
realizada anteriormente no script `consulta_cep.py`.

Após a correção, `comparar_enderecos.py` foi executado novamente,
sem erros.

Resultados confirmados:
- 47 clientes analisados;
- 15 CEPs consultados;
- 28 clientes com CEP encontrado;
- 13 clientes com CEP ausente;
- 3 clientes com CEP inválido;
- 3 clientes com CEP não encontrado;
- 28 diferenças de nomenclatura dos bairros;
- 3 possíveis conflitos de localização.

O arquivo `auditoria_enderecos.csv` foi gerado novamente.

A integração de leitura entre os dois scripts foi validada.

## Conferência final dos separadores CSV — 14/11/2026

Foi realizada uma inspeção das operações `read_csv` e `to_csv`
nos cinco scripts do projeto.

A conferência confirmou que todas as operações de leitura e
gravação utilizam explicitamente o separador `sep=";"`.

Não foram identificadas outras incompatibilidades de separador.

A padronização dos arquivos CSV e das operações de entrada
e saída dos scripts foi concluída.

