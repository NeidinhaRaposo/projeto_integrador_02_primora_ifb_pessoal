# Matriz de conformidade · estágio individual

Referências em requisitos/. A rubrica mencionada no desafio não acompanha os quatro arquivos fornecidos. Os números identificam controles desta revisão. **Local** indica execução no computador de desenvolvimento, **memória** identifica SQLite transitório, **inspeção** identifica conferência de código ou documento. Persistência e suíte validadas no [Ubuntu com PostgreSQL](validacao_ubuntu.md). [Evidências](validacao_ambiente_estagio.md) · [Autoria](autoria.md)

## 02 - Desafio_1_Backend_ETL.pdf

| ID | Requisito | Arquivo ou decisão | Evidência |
|---|---|---|---|
| E01 | Extração em Python | scripts/analise_inicial.py e tratamento_dados.py | Local, 47 linhas e 11 campos |
| E02 | Limpeza e enriquecimento | scripts/tratamento_dados.py, consulta_cep.py e comparar_enderecos.py | Local, seis derivados reproduzidos com cache |
| E03 | Base para relatórios regionais | carteira/views.py, DistribuicaoRegional | Memória, dez grupos somam 47 |
| E04 | Carga SQL | scripts/integracao_postgresql.py e carteira/models.py | Memória, carga, repetição e reversão. PostgreSQL 16.15 validado |
| E05 | Valor anterior, posterior e critério ou fonte | auditoria_tratamento.csv, auditoria_enderecos.csv, validacao_ceps.csv e Auditoria | 91 transformações com motivo e 109 alertas |
| E06 | Testes automatizados da normalização | testes/test_*.py | Local, 26 sucessos |
| E07 | Simular rede nos testes | testes/test_ceps.py | Cinco casos com validação local e mocks, sem ViaCEP ao vivo |
| E08 | Regras, limites e conflitos | [Fluxo de dados](integracao_estagio.md) e documentos de tratamento | Inspeção, revisão manual preservada |
| E09 | Relatório de uma a duas páginas | [Decisões do ETL](decisoes_etl.pdf) | PDF de uma página |
| E10 | Cenário autocontido | dados/02-clientes_distribuidora_vetor.csv | Somente dados fictícios e referência postal pública |
| E11 | Justificar hipóteses próprias | [Relatório](relatorio_tecnico_etl.md) | Inspeção, critérios e motivos documentados |

O uso de dicionário e consulta externa é uma escolha entre as abordagens sugeridas. Não se atribuem regras de negócio à empresa real.

## 02 - LEIAME.pdf e 02-clientes_distribuidora_vetor.csv

| ID | Campo ou caso | Implementação | Evidência local |
|---|---|---|---|
| D01 | id_cliente | Cliente.id_cliente e código na URL | 47 identificadores, teste de duplicação e imutabilidade |
| D02 | razao_social | DadosComerciais, AceiteDaAmostra | Edição preservada após reimportar |
| D03 | cnpj | validar_cnpjs.py e DocumentoNumerico | Nove apresentações alteradas, 47 alertas |
| D04 | telefone | padronizar_telefone e testes/test_telefones.py | 25 alterações, incluindo tratamento de DDI |
| D05 | email | auditoria_emails.csv | 14 alertas, 47 fichas aceitas em PUT |
| D06 | bairro_informado | padronizar_bairro e chave_geografica | 33 mudanças, Guará e subdivisões separados |
| D07 | cep vazio ou inválido | consulta_cep.py e comparar_enderecos.py | 13 ausentes, três inválidos, três não encontrados |
| D08 | CEP divergente ou sem referência segura | importar_auditoria_enderecos | 22 diferenças, três conflitos e três revisões do Areal. Sem inferência de CEP para Guará |
| D09 | cidade e uf | CSV e ClienteOriginal.dados_originais | 47 registros de Brasília, DF |
| D10 | data_cadastro | padronizar_data, DataDeEntrada | Quatro formatos e 24 alterações |
| D11 | vendedor_responsavel | importar_clientes e CarteiraIndividual | Cinco responsáveis e duas rotas equivalentes |

## 02 - Desagio Primora.pdf · API e estrutura

A parte de dados remete aos controles acima. Caminhos sob /api/ em carteira/urls.py e estagio/urls.py. As classes de consulta e manutenção ficam em carteira/views.py. Os testes citados estão em carteira/tests.py.

| ID | Requisito | Implementação | Evidência |
|---|---|---|---|
| A01 | Django REST sobre a base tratada | estagio/settings.py, carteira/models.py e carga ORM | Memória, 47 fichas e 47 PUT autenticados |
| A02 | Campos do cliente pós-ETL | carteira/contratos.py, DadosComerciais expõe id_cliente, razao_social, cnpj_normalizado, telefone_normalizado, email, bairro_normalizado, cep_normalizado, data_cadastro_normalizado e vendedor_id | Inspeção do schema e teste de ficha mínima |
| A03 | Dados do vendedor | DadosResponsavel expõe id_vendedor e nome_vendedor | Memória, Atendimento |
| A04 | Listar e criar clientes | clientes/, ListaComercial | Consulta, criação e erros validados |
| A05 | Detalhe e manutenção | clientes/{id_cliente}/, FichaComercial | GET, PUT, PATCH e DELETE verificados |
| A06 | CRUD do vendedor | vendedores/ e vendedores/{id_vendedor}/ | Criação, leitura, alterações, exclusão e conflito 409 |
| A07 | Agrupar clientes | relatorios/bairros/ | Counter independente e grupo nulo |
| A08 | Clientes por bairro | clientes/bairro/{nome}/, Localidades | Memória, texto parcial, acentos, caixa e lista vazia |
| A09 | Clientes por responsável | clientes/vendedor/{id_vendedor}/ | Partição dos 47 clientes |
| A10 | Carteira no detalhe de vendedor | vendedores/{id_vendedor}/clientes/ | Mesma carteira para cada responsável, vendedor inexistente 404 |
| A11 | Django Auth e Token DRF | auth/token/, ObtainAuthToken | Emissão sem token anterior e recusa de senha incorreta |
| A12 | Leitura pública | IsAuthenticatedOrReadOnly | AcessoHTTP, escrita anônima recusada nas duas entidades |
| A13 | Escrita autenticada | TokenAuthentication | Atendimento, manutenção autenticada e recusa de chave inválida |
| A14 | Todas as entidades no admin | carteira/admin.py | Registro dos cinco modelos testado |
| A15 | Auditoria fora da API | HistoricoProtegido e URLs explícitas | Sem rota histórica no schema, acesso anônimo ao admin redirecionado, inclusão manual vedada |
| A16 | OpenAPI com drf-spectacular | estagio/settings.py e estagio/urls.py | Schema validado com --fail-on-warn |
| A17 | Redoc | redoc/ | HTTP 200, renderização confirmada no Firefox |
| A18 | Interface interativa | docs/ | HTTP 200 e [manual](api_estagio.md), renderização confirmada no Firefox |

## Entregáveis técnicos

| ID | Entrega | Evidência |
|---|---|---|
| F01 | Repositório GitHub organizado | Pastas do pessoal conferidas. Publicação não autorizada nesta etapa |
| F02 | Modelos, rotas, controle e regras | carteira/models.py, urls.py, views.py, contratos.py e scripts/ |
| F03 | Dependências | requirements.txt, conferência de versões e pip check |
| F04 | Migrações | 0001_origem_e_carteira e 0002_plural_clientes_originais aplicadas em memória e em PostgreSQL 16.15 |
| F05 | Descrição no README | Objetivo, dados e funcionamento |
| F06 | Criação de ambiente | README e [roteiro](retomada_postgresql.md) |
| F07 | Instalação de pacotes | Comandos com Python da .venv |
| F08 | Configuração | .env.example e roteiro de bases isoladas |
| F09 | Início do servidor | Comandos de createsuperuser e runserver no README |
| F10 | API Markdown ou Swagger | Manual e duas interfaces HTTP |
| F11 | MER | [Cinco entidades e relações](modelagem_banco.md) |
| F12 | DER | [Chaves, tipos e nulabilidade](modelagem_banco.md). Cinco tabelas, 30 nomes de colunas e vínculo de vendedor conferidos no PostgreSQL |

O aceite final requer os passos da [retomada](retomada_postgresql.md) e revisão pessoal da autora. Os números da antiga experiência coletiva não constituem evidência desta versão.
