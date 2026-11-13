# projeto_integrador_02_primora_ifb_pessoal
Repositório pessoal de estudos e testes do Projeto Integrador Primora | Bolsa Futuro Digital - IFB | Python, Pandas, PostgreSQL e Django.

# Projeto Integrador 02 — Primora

Repositório pessoal de estudos e testes do Projeto Integrador Primora | Bolsa Futuro Digital — IFB.

## 1. Sobre o projeto

O Projeto Primora tem como objetivo desenvolver uma solução para tratamento, organização, validação e disponibilização de dados cadastrais de clientes e vendedores.

O desenvolvimento utiliza Python, Pandas, PostgreSQL e Django.

Este repositório é utilizado para desenvolvimento e testes das rotinas de processamento de dados.

## 2. Tecnologias

- Python
- Pandas
- PostgreSQL — integração prevista
- Django — integração prevista
- API ViaCEP
- Git

## 3. Estrutura dos arquivos

### Dados

- `dados/02-clientes_distribuidora_vetor.csv`: base original de clientes, preservada sem alterações.

### Dados tratados

- `dados/tratados/clientes_tratados.csv`: dados resultantes do tratamento.
- `dados/tratados/auditoria_tratamento.csv`: histórico das alterações realizadas.
- `dados/tratados/auditoria_emails.csv`: registro das inconsistências identificadas nos e-mails.
- `dados/tratados/validacao_ceps.csv`: resultados das consultas de CEP.
- `dados/tratados/auditoria_enderecos.csv`: comparação entre os bairros cadastrados e os retornados pelo ViaCEP.

### Scripts

- `scripts/analise_inicial.py`: análise inicial dos dados.
- `scripts/tratamento_dados.py`: tratamento e padronização dos dados cadastrais.
- `scripts/validar_cnpjs.py`: verificação de formato e dígitos verificadores dos CNPJs.
- `scripts/consulta_cep.py`: consultas de CEP por serviço externo.
- `scripts/comparar_enderecos.py`: comparação e auditoria dos endereços.

### Documentação

A pasta `documentacao` contém os registros técnicos das análises, tratamentos e validações:

- `diagnostico_inicial.md`
- `tratamento_bairros.md`
- `tratamento_cnpjs.md`
- `tratamento_datas.md`
- `tratamento_telefones.md`
- `validacao_emails.md`
- `validacao_ceps.md`
- `validacao_campos_cadastrais.md`

## 4. Processamento dos dados

A base utilizada contém 47 clientes e 11 campos cadastrais.

Foram implementadas rotinas de padronização para:

- Bairros.
- Telefones.
- Datas de cadastro.
- Formatação dos CNPJs.

Também foram realizadas verificações de identificadores, razões sociais, e-mails, CEPs, cidades, unidades federativas e vendedores responsáveis.

## 5. Auditoria

O processamento mantém os dados originais preservados e gera arquivos independentes para registrar alterações e inconsistências.

Na revisão de 13/11/2026, foram identificadas:

- 33 alterações de bairros.
- 25 alterações de telefones.
- 24 alterações de datas.
- 9 alterações de formatação de CNPJs.
- 91 registros de alterações no total.
- 14 ocorrências na auditoria de e-mails.

A auditoria de endereços contempla os 47 clientes.

## 6. Limitações identificadas

A validação matemática dos CNPJs identificou 47 registros com dígitos verificadores inválidos.

Na análise dos e-mails, foram identificados quatro clientes compartilhando um endereço e dez endereços com caracteres não ASCII.

A análise de CEPs identificou registros ausentes, inválidos, não encontrados e possíveis divergências de localização.

As inconsistências foram registradas sem substituição automática por informações não confirmadas.

## 7. Execução

Com o ambiente virtual Python ativado, executar os scripts a partir da raiz do projeto.

Tratamento dos dados:

```bash
python scripts/tratamento_dados.py
```

Validação dos CNPJs:

```bash
python scripts/validar_cnpjs.py
```

Comparação dos endereços:

```bash
python scripts/comparar_enderecos.py
```

As dependências do projeto estão relacionadas no arquivo `requirements.txt`.

## 8. Próximas etapas

- Integração dos dados tratados com PostgreSQL.
- Integração com a API desenvolvida em Django.
- Implementação e execução dos testes necessários.
- Revisão da documentação técnica.
- Preparação da apresentação final.

## 9. Instituição

Projeto Integrador desenvolvido no âmbito do programa Bolsa Futuro Digital — Instituto Federal de Brasília (IFB).
