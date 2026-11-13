# Diagnóstico e Validação dos E-mails
## Projeto Integrador 02 — Primora

### 1. Objetivo

Analisar os endereços de e-mail cadastrados na base de clientes da Distribuidora Vetor, identificando inconsistências de estrutura, duplicidades e caracteres que possam exigir tratamento específico.

O procedimento busca preservar os dados originais e registrar os resultados para subsidiar as próximas etapas do Projeto Primora.

### 2. Conjunto de dados

- Arquivo analisado: `dados/tratados/clientes_tratados.csv`
- Arquivo original: `dados/02-clientes_distribuidora_vetor.csv`
- Clientes analisados: 47
- Campo analisado: `email`
- Data da atividade: 13/11/2026

### 3. Metodologia

A análise foi realizada utilizando Python e Pandas, por meio de comandos executados no terminal do ambiente virtual do projeto.

Foram verificadas:

1. A presença de valores ausentes.
2. A ocorrência de endereços duplicados.
3. A presença de caracteres não ASCII.
4. A estrutura básica dos endereços, utilizando expressão regular.

A expressão regular utilizada para verificar a estrutura básica foi:

```python
r'[^@\s]+@[^@\s]+\.[^@\s]+'
```

Essa verificação identifica a presença de uma parte local, do símbolo `@` e de um domínio com ponto, sem espaços.

O teste não representa uma validação completa de todos os requisitos técnicos de endereços eletrônicos.

### 4. Resultados obtidos

| Verificação | Quantidade |
|---|---:|
| Clientes analisados | 47 |
| E-mails ausentes | 0 |
| E-mails com estrutura básica inválida | 0 |
| E-mails com caracteres não ASCII | 10 |
| Endereços distintos repetidos | 1 |
| Clientes que compartilham o endereço repetido | 4 |
| Ocorrências duplicadas além da primeira | 3 |

### 5. Análise das duplicidades

Foi identificado o endereço `contato@distribuidor.com.br` associado a quatro clientes:

| Cliente | E-mail |
|---|---|
| CLI0007 | contato@distribuidor.com.br |
| CLI0021 | contato@distribuidor.com.br |
| CLI0031 | contato@distribuidor.com.br |
| CLI0039 | contato@distribuidor.com.br |

A duplicidade foi identificada e sinalizada para verificação.

Não foi realizada substituição automática, pois o compartilhamento de um endereço eletrônico entre diferentes cadastros não comprova, isoladamente, um erro.

### 6. Caracteres não ASCII

Foram identificados dez endereços com caracteres acentuados nos domínios.

| Cliente | E-mail |
|---|---|
| CLI0002 | contato@comercialsão.com.br |
| CLI0004 | contato@empóriovalev.com.br |
| CLI0014 | contato@depósitosãor.com.br |
| CLI0018 | contato@armazémplana.com.br |
| CLI0022 | contato@comercialágu.com.br |
| CLI0025 | contato@empóriodopro.com.br |
| CLI0029 | contato@armazémfazen.com.br |
| CLI0038 | contato@empóriochãov.com.br |
| CLI0044 | contato@depósitocerr.com.br |
| CLI0046 | contato@armazémboaco.com.br |

Domínios internacionalizados podem utilizar caracteres Unicode e possuem mecanismos específicos de representação, como IDNA.

Portanto, a presença de caracteres acentuados não é suficiente para classificar automaticamente esses endereços como inválidos.

A compatibilidade desses domínios com os sistemas que utilizarão os dados deverá ser considerada na integração.

### 7. Preservação dos dados

Nenhum endereço eletrônico foi alterado nesta etapa.

Os valores originais foram preservados, evitando a criação de endereços não confirmados ou a substituição indevida de informações cadastrais.

A análise realizada foi exclusivamente diagnóstica.

### 8. Limitações e pendências

A validação realizada não comprova:

- A existência dos domínios.
- A existência das caixas de e-mail.
- A capacidade de recebimento de mensagens.
- A titularidade dos endereços.
- A compatibilidade de todos os domínios internacionalizados com os sistemas de destino.

Permanecem sinalizados para análise os quatro cadastros que compartilham um endereço e os dez endereços com caracteres não ASCII.

Não foi implementada, nesta etapa, uma rotina permanente de validação dos e-mails nem um arquivo CSV específico para auditoria dessas ocorrências.

Essas necessidades deverão ser avaliadas antes da conclusão do processamento e da integração dos dados.

### 9. Registro da atividade

**Data:** 13/11/2026.

**Atividades desenvolvidas:** conferência dos 47 endereços eletrônicos, identificação de duplicidades, identificação de caracteres não ASCII, validação automatizada da estrutura básica e documentação das inconsistências.

**Resultado:** diagnóstico concluído, sem alterações nos endereços originais. As ocorrências identificadas permanecem registradas para tratamento ou validação posterior, conforme os requisitos do projeto.

### 10. Implementação da auditoria de e-mails — 13/11/2026

Foi implementada no script `scripts/tratamento_dados.py` uma rotina automatizada para identificar e registrar inconsistências nos endereços eletrônicos.

A rotina utiliza Pandas para identificar endereços compartilhados entre clientes e caracteres não ASCII.

As ocorrências são armazenadas em uma estrutura independente da auditoria de alterações.

**Arquivo gerado:** `dados/tratados/auditoria_emails.csv`

**Colunas do arquivo:**
- `id_cliente`
- `email`
- `tipo_inconsistencia`
- `observacao`

**Resultados da execução:**
- 4 registros referentes a e-mail compartilhado.
- 10 registros referentes a caracteres não ASCII.
- 14 ocorrências registradas no total.

A execução também confirmou a preservação dos 91 registros da auditoria de tratamento.

Nenhum endereço eletrônico foi modificado.

A rotina foi executada com sucesso em 13/11/2026.

**Observação:** a auditoria de e-mails registra inconsistências identificadas, não alterações realizadas. As ocorrências permanecem disponíveis para análise nas próximas etapas do projeto.