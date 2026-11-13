# Tratamento e Validação dos CNPJs

## 1. Objetivo

Padronizar a apresentação dos CNPJs dos clientes e verificar sua validade matemática, preservando os dados originais e garantindo a rastreabilidade das alterações.

## 2. Metodologia

O tratamento foi implementado no script `scripts/tratamento_dados.py`, utilizando Python e Pandas.

A função `padronizar_cnpj()`:

- Preserva valores ausentes.
- Extrai os caracteres numéricos.
- Verifica se existem exatamente 14 dígitos.
- Aplica a máscara `00.000.000/0000-00`.
- Preserva valores que não atendem ao tamanho esperado.

As alterações são registradas no arquivo `dados/tratados/auditoria_tratamento.csv`.

## 3. Resultados da padronização

Foram analisados 47 registros de clientes.

- CNPJs padronizados: 9.
- CNPJs com formatação correta após o tratamento: 47.
- CNPJs fora do formato esperado: 0.

## 4. Validação matemática

Foi realizado um teste independente para verificar os dois dígitos verificadores de cada CNPJ, utilizando o algoritmo de módulo 11.

Resultados:

- CNPJs analisados: 47.
- CNPJs matematicamente válidos: 0.
- CNPJs matematicamente inválidos: 47.

A validação foi implementada no script scripts/validar_cnpjs.py, permitindo reproduzir a verificação dos dígitos verificadores e da formatação dos CNPJs. O script pode ser executado pelo comando python scripts/validar_cnpjs.py.

A validação matemática não corresponde a uma consulta cadastral à Receita Federal.

## 5. Tratamento das inconsistências

Os 47 CNPJs foram preservados, apesar de não atenderem à validação matemática.

Essa decisão evita a criação de números fictícios adicionais ou alterações indevidas em identificadores de clientes.

Os resultados indicam a possibilidade de utilização de dados sintéticos no conjunto fornecido, mas não permitem confirmar sua origem.

## 6. Auditoria

A padronização dos CNPJs acrescentou nove registros à auditoria.

O total acumulado passou de 62 para 71 registros, distribuídos entre:

- Bairros: 13 alterações.
- Telefones: 25 alterações.
- Datas de cadastro: 24 alterações.
- CNPJs: 9 alterações.

A auditoria registra as modificações de formatação. A validação matemática foi realizada separadamente e seus resultados estão documentados neste arquivo.

## 7. Preservação dos dados

O arquivo CSV original permanece inalterado.

Os dados padronizados são exportados para `dados/tratados/clientes_tratados.csv`, enquanto as alterações são registradas em `dados/tratados/auditoria_tratamento.csv`.

## 8. Revalidação dos CNPJs — 13/11/2026

Foi realizada uma nova execução do script `scripts/validar_cnpjs.py`, utilizando os dados atualizados de `dados/tratados/clientes_tratados.csv`.

### 8.1. Resultados

| Verificação | Quantidade |
|---|---:|
| Clientes analisados | 47 |
| CNPJs com formatação correta | 47 |
| CNPJs fora do formato | 0 |
| CNPJs matematicamente válidos | 0 |
| CNPJs matematicamente inválidos | 47 |
| CNPJs com formatação modificada pelo tratamento | 9 |

A execução confirmou os resultados da validação anterior.

### 8.2. Atualização da auditoria

Após a ampliação das regras de padronização dos bairros, a auditoria geral passou a apresentar 91 registros:

- Bairros: 33 alterações.
- Telefones: 25 alterações.
- Datas cadastrais: 24 alterações.
- CNPJs: 9 alterações.

### 8.3. Conclusão

Todos os CNPJs apresentam a máscara de formatação estabelecida, mas nenhum atende à validação matemática dos dígitos verificadores.

Os identificadores foram preservados, sem substituição ou geração de novos números.

A validação matemática permanece documentada separadamente das alterações de formatação.