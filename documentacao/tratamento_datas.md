# Tratamento e Padronização das Datas Cadastrais

## 1. Objetivo

Padronizar as datas de cadastro dos clientes da Distribuidora Vetor, garantindo consistência dos dados para utilização nas próximas etapas do Projeto Primora.

## 2. Base de dados

- Arquivo de origem: `dados/02-clientes_distribuidora_vetor.csv`
- Total de clientes: 47
- Campo tratado: `data_cadastro`
- Data da atividade: 06/11/2026

## 3. Problema identificado

Foram encontrados quatro formatos diferentes de datas:

- AAAA-MM-DD
- DD/MM/AAAA
- DD-MM-AAAA
- Mês abreviado em inglês, dia e ano

A ausência de padronização poderia dificultar a importação e o processamento dos registros no banco de dados.

## 4. Metodologia

O tratamento foi implementado no arquivo `scripts/tratamento_dados.py`, utilizando Python e Pandas.

A função `padronizar_data()` identifica os formatos conhecidos e converte as datas para o padrão `AAAA-MM-DD`.

Valores ausentes ou não reconhecidos são preservados para análise posterior, evitando alterações sem confirmação.

As mudanças são registradas individualmente na auditoria, com identificação do cliente, valor original, valor tratado e motivo da alteração.

## 5. Resultados

- Clientes analisados: 47
- Datas padronizadas: 24
- Datas válidas após o tratamento: 47
- Datas inválidas: 0
- Datas fora do formato: 0

O processamento completo gerou 62 registros de auditoria:

- 13 alterações de bairros;
- 25 alterações de telefones;
- 24 alterações de datas cadastrais.

## 6. Arquivos atualizados

- `scripts/tratamento_dados.py`
- `dados/tratados/clientes_tratados.csv`
- `dados/tratados/auditoria_tratamento.csv`

O arquivo original foi preservado.

## 7. Testes realizados

O script principal foi executado com sucesso.

Também foi realizada uma validação independente utilizando `pd.to_datetime()` com o formato `%Y-%m-%d` e tratamento de erros.

Os testes confirmaram que todos os 47 registros possuem datas válidas e padronizadas.

## 8. Limitações

O tratamento verifica a validade das datas e a consistência do formato, mas não comprova a veracidade das datas informadas pelos clientes.

Datas não reconhecidas pelo algoritmo são preservadas para investigação, sem correção automática.

## 9. Registro da atividade

**Data:** 06/11/2026

**Atividade:** implementação, execução, auditoria e validação da padronização das datas cadastrais.

**Resultado:** tratamento concluído e validado, com 24 datas padronizadas e 47 datas válidas.

### 10. Revalidação das datas cadastrais — 13/11/2026

Foi realizada uma nova verificação das datas de cadastro presentes no arquivo `dados/tratados/clientes_tratados.csv`, após a atualização do tratamento dos bairros.

A conferência contemplou os 47 registros de clientes.

#### 10.1. Validação automatizada

Foi executado um teste independente utilizando Python e Pandas, com os seguintes critérios:

- Verificação do formato `AAAA-MM-DD`, conforme a representação de datas da ISO 8601.
- Conversão utilizando `pd.to_datetime()` com o formato `%Y-%m-%d`.
- Identificação de valores ausentes, formatos incorretos e datas inexistentes no calendário.

#### 10.2. Resultados

| Verificação | Resultado |
|---|---:|
| Datas analisadas | 47 |
| Datas fora do formato | 0 |
| Datas inválidas | 0 |
| Datas válidas | 47 |
| Datas modificadas pelo tratamento | 24 |

O terminal apresentou o seguinte resultado:

```text
Datas inválidas: 0
Nenhuma encontrada.
```

A execução atualizada do script principal gerou 91 registros de auditoria, considerando as alterações realizadas nos bairros, telefones, datas e CNPJs.

#### 10.3. Conclusão

A revalidação confirmou que todas as 47 datas cadastrais apresentam formato padronizado e correspondem a datas válidas no calendário.

Não foram necessárias alterações adicionais nas regras de tratamento das datas.

A verificação não comprova a veracidade das informações cadastrais fornecidas na origem.