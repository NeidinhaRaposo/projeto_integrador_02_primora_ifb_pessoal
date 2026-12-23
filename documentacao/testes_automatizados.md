# Catálogo de testes individuais

[Validação no Ubuntu e comandos Bash](validacao_ubuntu.md) · PostgreSQL 16.15 exclusivo na porta 55432 · 47 testes aprovados em 22/12/2026.

Os 26 casos de dados preservam a lógica original de Neidiman. Os 21 de carteira foram elaborados com assistência de IA a partir do enunciado e dos dados. O cliente HTTP usa a infraestrutura do Django e as senhas de ensaio são geradas em memória. Consulte [procedimento e comandos](retomada_postgresql.md) e [resultados](validacao_ambiente_estagio.md).

## testes/test_bairros.py · TestPadronizacaoBairros

Verifica casos usuais e exceções do tratamento de bairros.

| Método | Verificação |
|---|---|
| `test_vicente_pires` | Reconhece a abreviação de Vicente Pires. |
| `test_aguas_claras` | Recupera a grafia acentuada de Águas Claras. |
| `test_bairro_desconhecido` | Preserva o nome ausente do dicionário. |
| `test_valor_ausente` | Mantém a ausência de bairro. |

## testes/test_ceps.py · TestConsultaCEP

Verifica casos usuais e exceções do tratamento de ceps.

| Método | Verificação |
|---|---|
| `test_cep_incompleto` | Evita consulta com menos de oito dígitos. |
| `test_cep_zerado` | Impede consultar o código composto só de zeros. |
| `test_cep_valido` | Encaminha o CEP sem hífen ao serviço simulado. |
| `test_cep_nao_encontrado` | Trata o indicador de endereço inexistente. |
| `test_cep_encontrado` | Preserva os dados de endereço da resposta simulada. |

## testes/test_cnpjs.py · TestPadronizacaoCNPJs

Verifica casos usuais e exceções do tratamento de cnpjs.

| Método | Verificação |
|---|---|
| `test_cnpj_sem_mascara` | Aplica a máscara aos dígitos puros. |
| `test_cnpj_ja_formatado` | Evita duplicar a pontuação existente. |
| `test_cnpj_com_pontuacao_diferente` | Uniformiza separadores alternativos. |
| `test_cnpj_invalido` | Preserva a entrada fora do formato reconhecido. |
| `test_valor_ausente` | Evita transformar ausência em texto. |

## testes/test_datas.py · TestPadronizacaoDatas

Verifica casos usuais e exceções do tratamento de datas.

| Método | Verificação |
|---|---|
| `test_data_com_barras` | Converte dia, mês e ano separados por barras. |
| `test_data_com_hifens` | Interpreta o dia antes do mês no formato brasileiro. |
| `test_data_em_ingles` | Converte mês abreviado em inglês. |
| `test_data_padronizada` | Mantém a data ISO inalterada. |
| `test_data_invalida` | Preserva a data impossível para revisão. |
| `test_valor_ausente` | Mantém o valor nulo. |
| `test_string_vazia` | Preserva a entrada vazia. |

## testes/test_telefones.py · TestPadronizacaoTelefones

Verifica casos usuais e exceções do tratamento de telefones.

| Método | Verificação |
|---|---|
| `test_celular` | Formata o celular com DDD. |
| `test_celular_com_codigo_brasil` | Retira o código brasileiro antes de aplicar a máscara. |
| `test_telefone_fixo` | Distingue a quantidade de dígitos do telefone fixo. |
| `test_telefone_invalido` | Conserva o telefone inválido para revisão. |
| `test_valor_ausente` | Mantém o valor ausente sem criar um número. |

## carteira/tests.py · AcessoHTTP

Verifica a fronteira entre usuários públicos, operadores e equipe do admin.

| Método | Verificação |
|---|---|
| `test_login_invalido_nao_emite_chave` | Recusa segredo incorreto mesmo quando o usuário existe. |
| `test_sem_identificacao_so_pode_consultar` | Recusa todos os verbos de escrita nas duas coleções antes da consulta. |
| `test_chave_inventada_nao_autoriza_operacoes` | Não confunde a mera presença de cabeçalho com autenticação válida. |
| `test_documentacao_publica_e_historico_reservado` | Confere contrato publicado, interfaces e ausência de rotas de auditoria. Confere também a identidade do contrato, do Swagger, do Redoc e das listas HTML. |
| `test_administracao_interna_das_cinco_entidades` | Exige acesso de equipe para as tabelas e protege a trilha histórica. Confere também o título de entrada do Admin. |

## carteira/tests.py · Atendimento

Acompanha a abertura, transferência e encerramento de um cadastro.

| Método | Verificação |
|---|---|
| `test_registro_minimo_e_leitura_por_codigo` | Usa o código externo no endereço e preserva campos opcionais nulos. |
| `test_validacao_de_entrada` | Rejeita formatos inválidos, vendedor inexistente e ausência de obrigatórios. |
| `test_codigo_permanece_unico_e_estavel` | Não duplica um código nem troca a identidade em atualização parcial. |
| `test_transferencia_entre_carteiras` | Exige realocação antes de remover o responsável anterior. |
| `test_revisao_do_nome_comercial_do_vendedor` | Confere atualização integral e parcial no registro consultável. |
| `test_correcao_e_encerramento_da_ficha` | Atualiza todos os campos, confere o resultado e remove a ficha. |
| `test_edicao_parcial_atualiza_busca_e_preserva_identidade` | Confere a máscara de telefone e atualização da chave geográfica após PATCH. |
| `test_carteira_inexistente` | As duas formas de consultar a mesma carteira sinalizam ausência. |

## carteira/tests.py · AceiteDaAmostra

Confronta a API com a amostra fictícia real do enunciado, sem rede.

| Método | Verificação |
|---|---|
| `test_balanco_da_carga` | Conta os cinco conjuntos e identifica as três revisões do Areal. |
| `test_total_regional_conserva_a_populacao` | Compara a agregação SQL com uma contagem independente em Python. |
| `test_consulta_regional_tolera_acentos` | Pesquisa a mesma região com grafias distintas e abreviação por trecho. |
| `test_selecao_exata_de_subdivisao` | A busca livre inclui as subdivisões e o filtro as separa. |
| `test_carteiras_particionam_os_clientes` | Confere reciprocidade de rotas, filtro e cardinalidade de responsáveis. |
| `test_busca_combinada_com_documento_formatado` | Localiza um código com máscara e rejeita a combinação contraditória. |
| `test_reimportacao_respeita_edicao_e_exclusao` | Repete a carga após manutenção e verifica a retenção do original. |

## carteira/tests.py · FalhaDeLote

Verifica o isolamento da carga antes de qualquer cadastro persistido.

| Método | Verificação |
|---|---|
| `test_erro_no_ultimo_arquivo_reverte_o_lote` | A indisponibilidade da última auditoria desfaz inclusive os originais. |
