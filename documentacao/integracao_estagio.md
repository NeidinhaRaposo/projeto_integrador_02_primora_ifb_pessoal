# Fluxo individual de dados

A autora preservou a entrada em dados/02-clientes_distribuidora_vetor.csv e as regras do ETL pessoal. Os resultados derivados ficam em dados/tratados. A [modelagem](modelagem_banco.md) descreve o destino e o [roteiro](retomada_postgresql.md) ordena os comandos.

| Módulo em scripts/ | Operação e saídas |
|---|---|
| analise_inicial.py | Diagnóstico opcional, sem gravar na entrada |
| tratamento_dados.py | Leitura como texto com separador ponto e vírgula. Gera clientes_tratados.csv, auditoria_tratamento.csv, auditoria_emails.csv e auditoria_inconsistencias.csv |
| validar_cnpjs.py | Gera auditoria_cnpjs.csv com os resultados por cliente |
| consulta_cep.py | Consulta online opcional e atualização de validacao_ceps.csv. O ensaio reproduz a referência já salva |
| comparar_enderecos.py | Combina clientes e consulta postal em auditoria_enderecos.csv |
| integracao_postgresql.py | Inicializa estagio.settings quando executado diretamente. A função main usa a conexão ativa e o ORM de carteira dentro de transaction.atomic |

## Regras compartilhadas

- A máscara de CNPJ identifica apresentação. A API e o banco recebem 14 dígitos. O CEP conserva oito dígitos ou ausência. O banco preserva zeros porque os campos são textuais.
- A função padronizar_data aceita ISO, dia/mês/ano, dia-mês-ano e mês abreviado em inglês. Data impossível continua como evidência no CSV. Exige correção antes de entrar em um campo date.
- A regra de telefone usa DDD reconhecido e formata os números brasileiros, removendo o DDI quando aplicável. Entradas desconhecidas são mantidas para revisão. O serializer não certifica a existência do telefone.
- O dicionário de bairros conserva subdivisões. A chave de busca usa normalização Unicode e não substitui o valor exibido. A referência do ViaCEP gera alertas e não corrige automaticamente o cadastro.
- Os 14 alertas de e-mail não implicam 14 clientes distintos nem justificam unir fichas. Na entrada pela API aplica-se a validação de e-mail do framework.

## Reimportação

O primeiro registro JSON de cada código é retido. A carga pula o cliente existente antes da seleção do vendedor. O código já conhecido na origem e ausente do cadastro ativo é sinalizado para revisão, sem restauração silenciosa. Cadastros novos são vinculados pelo nome informado. Se houver homônimos ambíguos, a carga poderá falhar. A associação deve ser decidida por Neidiman antes de repetir a importação.

Transformações e inconsistências são buscadas pelas características da ocorrência. Repetir o mesmo lote em sequência preserva os totais. O histórico registra fatos do ETL, não cada edição realizada na API. Não há resolução automática de conflitos nem garantia de deduplicação entre execuções concorrentes. Usar um processo de carga por vez. A transação protege o banco e não desfaz geração prévia de CSV.

A primeira versão de integração SQL de Neidiman permanece no histórico pessoal em 7528501 e 2b78583. O carregador ativo preserva a evolução transacional de sua autoria. Não executar SQL de esquemas anteriores na base individual.
