# Diário do estágio individual · Faculdade São Francisco de Assis

**Única autora humana** — Neidiman Raposo Lima. O Codex auxiliou no desenvolvimento, na validação e na redação. Consulte a [declaração de autoria](autoria.md). Registro de 22/12/2026 em ordem de execução.

## Histórico resumido das etapas 01 a 15

1. Neidiman desenvolveu o diagnóstico, o ETL, integrações e 26 testes do repositório pessoal. A última revisão versionada anterior a esta intervenção é 09e390a.
2. Foi realizada uma experiência de integração com um projeto coletivo. Naquele contexto foram estudadas divergências de normalização, lacunas na auditoria do Areal e riscos de reimportação. Os resultados e a suíte daquela versão não compõem as evidências individuais.
3. A autora esclareceu o escopo individual. Foi feito um diagnóstico de proveniência por Git, comparação de arquivos e análise sintática. A identificação das contribuições próprias incluiu os incrementos de Neidiman em 1548efa. A autora aprovou a separação e a construção de uma nova aplicação a partir dos requisitos.
4. O diário completo anterior, o diagnóstico nominal e os anexos técnicos foram mantidos em arquivo local privado, separado da entrega. Os registros abaixo documentam a aplicação individual. Não se deve publicar o resguardo privado.

## 22/12/2026 — 16 · Aprovação e separação física

Neidiman aprovou o diagnóstico para o estágio individual da Faculdade São Francisco de Assis. Trabalhei apenas na raiz pessoal. Antes de escrever, conferi Get-Location, git status, git ls-files e os contratos do ETL. Adicionei /.resguardo-local/ ao .gitignore e confirmei a exclusão por git check-ignore. Com Copy-Item preservei documentação, README, scripts, testes e dependências. Com Move-Item, após verificar raiz, destino e ausência de links de redirecionamento, retirei config, vendas, manage.py e .env.example da árvore de entrega. Esses itens não estavam versionados. O resguardo privado não deve ser enviado, inclusive em ZIP. Não houve remoção definitiva nem acesso ao projeto oficial.

Executei .venv/Scripts/python.exe -m django startproject estagio . e -m django startapp carteira com Django 6.1.3. Novos arquivos gerados pelo framework. Referências de desenvolvimento funcional limitadas aos enunciados, ETL e incrementos de Neidiman identificados no diagnóstico. A organização escolhida usa URLs explícitas, recursos genéricos, identificador externo do CSV e busca portável. A assistência de IA na implementação, testes e redação precisa ser explicitada e revisada pela autora.

## 22/12/2026 — 17 · Nova camada individual

Editei estagio/settings.py, urls.py, asgi.py, wsgi.py, manage.py e carteira/apps.py sobre o gerador oficial. Perfil estagio/ensaio.py exclusivo em memória e .env.example para novo banco pessoal. requirements.txt mantém os 13 itens do HEAD pessoal e adiciona Django, DRF, drf-spectacular e python-dotenv pelas versões instaladas. O carregador scripts/integracao_postgresql.py mudou somente os imports de modelos e o módulo de configuração. Em carteira/models.py e admin.py incorporei apenas as faixas de Neidiman já identificadas, com conferência de SHA-256, e o campo temporal de auditoria. O admin histórico é somente leitura.

Escrevi carteira/contratos.py, views.py e urls.py com recursos genéricos, código comercial como PK, FK vendedor_id no JSON, chave de pesquisa independente de extensões SQL, resumo regional, autenticação DRF por token e documentação. No perfil estagio.ensaio, manage.py check, makemigrations carteira --noinput --name origem_e_carteira e spectacular --validate --fail-on-warn --file .venv/individual.yaml concluíram sem erros. Migração carteira/0001_origem_e_carteira independente da cadeia anterior. Nenhuma migração em servidor.

## 22/12/2026 — 18 · Testes de aceite da implementação individual

Criei carteira/tests.py com 21 métodos independentes em quatro grupos, usando django.test.Client, operadores efêmeros e casos orientados ao CSV de Neidiman. Os 26 testes de testes/ continuam intactos. Primeira execução com estagio.ensaio, manage.py test carteira --noinput e python -m unittest discover -s testes, 21 e 26 sucessos. A inspeção de .venv/individual.yaml mostrou que o esquema pedia token na própria emissão. Corrigi estagio/urls.py para aceitar credenciais sem autenticação prévia, separei entrada e resposta OpenAPI e incluí asserção de regressão. Alterei a leitura para .env.individual, ignorado pelo Git, e gerei credenciais locais efêmeras para o novo projeto, sem tocar no .env anterior. O arquivo de exemplo contém somente valores públicos.

Repeti check e spectacular --validate --fail-on-warn com perfil normal, sem conexão a servidor. No perfil de ensaio, makemigrations --dry-run --noinput --check e migrate --plan confirmaram a única migração de negócio. Repetição dos testes com 21 sucessos em 2,347 s e 26 em 0,004 s. pip check sem incompatibilidades. Não foram executados testes coletivos.

Em .venv/confere_individual, executei os main de tratamento, validação de CNPJ e comparação com a referência postal armazenada. Conferi igualdade campo a campo dos seis CSVs gerados. Por entrada padrão em memória, call_command de migração e conferência, importação real dos CSVs regenerados, emissão de token e 47 PUT das fichas consultadas. Todos retornaram 200. Conferidos 47 originais, 47 clientes, cinco vendedores, 91 transformações, 109 alertas e dez grupos incluindo um nulo. Testes cobriram ainda reimportação sem sobrescrita e reversão da transação. O PostgreSQL segue pendente.

## 22/12/2026 — 19 · Revisão de origem, documentação e transferência

A cópia integral das etapas anteriores, inclusive o diagnóstico e as decisões de escopo, foi separada do conteúdo publicável. O diário da entrega contém o resumo histórico e a sequência individual. Preservei os documentos próprios de diagnóstico e tratamento. Atualizei README, documentação da integração, manual, modelo de dados, matriz, resultados, catálogo de testes, relatório do ETL e roteiro PowerShell. Gerei o relatório PDF de uma página e conferi os deslocamentos internos. Declarei a participação substancial da IA em autoria.md para revisão acadêmica. O envio dos documentos recebidos como requisitos deve ser confirmado pela autora.

A conferência em Python com ast, difflib, hashlib e git show verificou os 28 arquivos Python ativos. Todos os 26 testes de Neidiman equivalem estruturalmente ao histórico pessoal. Os scripts conferem com a cópia preservada, exceto os imports e o módulo de configuração do carregador. Não há arquivos Python idênticos aos da aplicação coletiva. Comparando classes e funções inteiras, as quatro coincidências são ClienteOriginal, Inconsistencia e seus dois métodos de exibição, incrementos próprios de Neidiman. Os registros administrativos correspondentes também preservam trechos próprios identificados previamente. Nenhuma implementação atribuída à outra colaboradora foi identificada na entrega. Critérios e limites em autoria.md.

Confirmei as 17 versões pelo importlib.metadata e o manifesto por pip install --no-index --dry-run. O pip informou que não conseguiu limpar três áreas temporárias do Windows, sem falha na verificação. Não forcei remoção. O parser do PowerShell validou 14 blocos e compile validou os comandos Python embutidos. A conferência do DER com os metadados e MigrationLoader(None) encontrou as 30 colunas e cinco modelos previstos. O schema tem nove caminhos e permite emitir token sem autenticação anterior. A matriz contém 52 itens. Corrigi espaços finais detectados pelo git diff --check.

Para a transferência privada, a seleção parte de git ls-files -co --exclude-standard, restrita aos arquivos de raiz autorizados, estagio, carteira, scripts, testes, dados, requisitos e documentacao. Conferi links, referências inativas e ausência das credenciais privadas. O resguardo local, ambientes e configurações privadas ficam fora do pacote. Não enviar a pasta completa do computador. Sem acesso ao projeto oficial, commit ou push.

## 22/12/2026 — 20 · Ensaio de transferência

Extraí uma cópia de ensaio em .venv/ensaio_da_entrega sem arquivo de segredos, configuração anterior, códigos isolados ou histórico Git. Usei o interpretador da .venv já instalada. Os comandos da raiz extraída foram python -m unittest discover -s testes, manage.py check --settings=estagio.ensaio, manage.py test carteira --settings=estagio.ensaio --noinput e manage.py spectacular --settings=estagio.ensaio --validate --fail-on-warn. Resultados de 26 sucessos em 0,005 s, 21 sucessos em 2,318 s, check sem problemas e schema válido. A única atualização posterior ao ensaio foi este registro. Pacote privado Vetor-Individual.zip com 65 arquivos e arquivo SHA-256 ao lado, fora do versionamento. A validação do ZIP confere caminhos, integridade de compressão e bytes de cada arquivo.

Pendências da autora: revisar e compreender o material, confirmar regras de IA e distribuição dos enunciados, executar o roteiro de casa com PostgreSQL e registrar a validação definitiva. Não apresentar os resultados em memória como validação do servidor.

## 22/12/2026 — 21 · Conferência pré-commit e transferência exclusiva pelo GitHub

Neidiman definiu como único meio de transferência o repositório pessoal privado pelo GitHub Desktop. O registro do pacote na etapa 20 é histórico. Não usar esse pacote para a retomada. O roteiro documentacao/retomada_postgresql.md foi atualizado para clonagem ou atualização da main depois do push da autora. Reforcei .gitignore para arquivos ZIP e seus comprovantes SHA-256 fora da pasta de entrega. Nenhuma implementação mudou nesta conferência.

Na raiz pessoal, git status -sb -uall, git branch -vv, git remote -v, git config user.name e git rev-list --left-right --count HEAD...origin/main confirmaram main, HEAD 09e390a e zero de diferença com a referência local de origin/main. Origem de leitura e envio em https://github.com/NeidinhaRaposo/projeto_integrador_02_primora_ifb_pessoal.git. Sem consulta autenticada, a visibilidade privada e o estado atual no servidor devem ser conferidos pela autora. O índice estava vazio de alterações. Nenhum teste funcional foi repetido.

A conferência inicial dos 65 caminhos e bytes contra o inventário da versão individual encontrou igualdade integral. A procedência dos 28 arquivos Python continua a da etapa 19. A documentação identifica somente Neidiman Raposo Lima como autora humana da implementação individual e declara a contribuição de IA. Permanecem preservados os registros da experiência coletiva anterior e da separação, sem transferir autoria de terceiros. Conferi o .env.example e a exclusão dos segredos locais, ambientes, temporários, caches e resguardo com git check-ignore e git ls-files -ci --exclude-standard. O aviso de acesso a uma subpasta temporária da .venv ao enumerar ignorados não altera a exclusão da pasta inteira. O único alerta textual na busca por chaves era o comando do roteiro que gera o segredo aleatório e solicita a senha, sem conter seu valor. O parser conferiu os 13 blocos PowerShell e git diff --check saiu com código zero.

Os enunciados indicam dados fictícios e entrega pelo GitHub. Não foi localizada proibição expressa de inclusão no repositório privado nos arquivos fornecidos. Não há autorização presumida para publicação aberta. Se existir orientação institucional adicional, aplicá-la aos quatro insumos de requisitos antes de enviar. A execução usa dados/ e não depende de requisitos/. Os resultados locais de execução anteriores continuam registrados separadamente.

### Inventário para o GitHub Desktop

Esta é a fotografia anterior ao commit. Os 51 arquivos modificados ou novos devem aparecer em Changes. Os outros 14 já integram o histórico e seguirão na clonagem. O roteiro está entre os novos e precisa permanecer marcado. Não houve git add, commit ou push nesta conferência.

#### Modificados (19)

- `.gitignore`
- `README.md`
- `documentacao/integracao_postgresql.md`
- `documentacao/modelagem_banco.md`
- `documentacao/relatorio_tecnico_etl.md`
- `documentacao/testes_automatizados.md`
- `documentacao/testes_validacao_final.md`
- `requirements.txt`
- `scripts/analise_inicial.py`
- `scripts/comparar_enderecos.py`
- `scripts/consulta_cep.py`
- `scripts/integracao_postgresql.py`
- `scripts/tratamento_dados.py`
- `scripts/validar_cnpjs.py`
- `testes/test_bairros.py`
- `testes/test_ceps.py`
- `testes/test_cnpjs.py`
- `testes/test_datas.py`
- `testes/test_telefones.py`

#### Novos (32)

- `.env.example`
- `carteira/__init__.py`
- `carteira/admin.py`
- `carteira/apps.py`
- `carteira/contratos.py`
- `carteira/migrations/0001_origem_e_carteira.py`
- `carteira/migrations/__init__.py`
- `carteira/models.py`
- `carteira/tests.py`
- `carteira/urls.py`
- `carteira/views.py`
- `dados/tratados/auditoria_cnpjs.csv`
- `dados/tratados/auditoria_inconsistencias.csv`
- `documentacao/api_estagio.md`
- `documentacao/autoria.md`
- `documentacao/decisoes_etl.pdf`
- `documentacao/diario_desenvolvimento.md`
- `documentacao/integracao_estagio.md`
- `documentacao/matriz_conformidade.md`
- `documentacao/retomada_postgresql.md`
- `documentacao/validacao_ambiente_estagio.md`
- `estagio/__init__.py`
- `estagio/asgi.py`
- `estagio/ensaio.py`
- `estagio/settings.py`
- `estagio/urls.py`
- `estagio/wsgi.py`
- `manage.py`
- `requisitos/02 - Desafio_1_Backend_ETL.pdf`
- `requisitos/02 - Desagio Primora.pdf`
- `requisitos/02 - LEIAME.pdf`
- `requisitos/02-clientes_distribuidora_vetor.csv`

#### Já versionados e inalterados (14)

- `dados/02-clientes_distribuidora_vetor.csv`
- `dados/tratados/auditoria_emails.csv`
- `dados/tratados/auditoria_enderecos.csv`
- `dados/tratados/auditoria_tratamento.csv`
- `dados/tratados/clientes_tratados.csv`
- `dados/tratados/validacao_ceps.csv`
- `documentacao/diagnostico_inicial.md`
- `documentacao/tratamento_bairros.md`
- `documentacao/tratamento_cnpjs.md`
- `documentacao/tratamento_datas.md`
- `documentacao/tratamento_telefones.md`
- `documentacao/validacao_campos_cadastrais.md`
- `documentacao/validacao_ceps.md`
- `documentacao/validacao_emails.md`

Mensagem sugerida para a autora — **Conclui a implementação individual do estágio com ETL, API Django, testes e roteiro PostgreSQL**.

## 22/12/2026 — 22 · Finalização visual e editorial

A revisão partiu da árvore pessoal limpa na revisão a7e7195. Consultei somente a abertura do README oficial como referência estética para tulipa, centralização, badges e divisórias. Redigi o texto da aplicação individual a partir dos materiais do estágio. Mantive Neidiman Raposo Lima como única autora humana e a Faculdade São Francisco de Assis como instituição. A seção de autoria explicita a assistência substancial do Codex.

- **README.md** — capa, faixa de tecnologias, sumário com navegação, objetivos, funcionalidades, arquitetura, fluxo ETL, diretórios, modelos, rotas, instalação, execução e resultados. O índice dá acesso aos 20 documentos Markdown da pasta.
- **documentacao/modelagem_banco.md** — reorganização da leitura, imagens vetoriais ampliáveis e definições Mermaid preservadas em seções recolhíveis. Os diagramas exibidos são arquivos locais, sem depender de serviço de geração externo.
- **documentacao/visual/** — criação de capa.svg, tecnologias.svg, mer.svg e der.svg. A paleta segue o relatório individual. As ilustrações e badges foram preparados com assistência do Codex.
- **Relatório** — renderizei decisoes_etl.pdf em uma página com Windows.Data.Pdf. A ligação inicial de AsTask falhou e foi corrigida selecionando a sobrecarga IAsyncAction. Conferi título, identificação, texto, acentos e rodapé sem cortes. O PDF permaneceu inalterado.
- **Revisão gráfica** — após bloqueio do navegador pelo sandbox, a renderização local autorizada no Chrome sem janela permitiu inspecionar as quatro imagens. Conferi os cinco modelos, os nomes das 30 colunas e a legibilidade das chaves. As imagens transitórias ficaram em área ignorada. Não houve pré-visualização no GitHub remoto.
- **Navegação** — conferência de caminhos e fragmentos nos 21 Markdown por leitura local, incluindo links HTML e imagens. As 97 referências internas foram resolvidas. Os endereços externos e do servidor local ficaram fora dessa verificação.

Os resultados de 26 testes de ETL e 21 da aplicação foram preservados como evidência anterior. A validação PostgreSQL segue pendente. Não executei testes funcionais, não instalei dependências e não alterei código-fonte. A revisão não inclui commit ou push.

## 22/12/2026 · Validação individual no Ubuntu

A partir de 0b0afcd, com assistência do Codex, a preparação preservou a .venv 3.12 e instalou as 17 versões fixadas na .venv314. A tentativa de instalação isolada não encontrou certifi. A repetição com acesso à rede resolveu o problema. Os seis derivados reproduzidos em cópia local coincidiram com a entrega. Os 47 testes passaram no ensaio em memória.

O serviço em 5432 exigiu autenticação administrativa. O trabalho prosseguiu em PostgreSQL 16.15 exclusivo na porta 55432. A libpq resolveu o acesso ao socket abstrato após falha de resolução pelo psycopg. O catálogo foi conferido antes da criação do papel restrito e das duas bases UTF-8. O arquivo privado foi gerado com permissão 600. A execução aplicou 24 migrações, validou o OpenAPI e repetiu a integração. O novo scripts/conferir_entrega.py confirmou 5/47/47/91/109 nas duas cargas, os três clientes do Areal e os 47 vínculos. Passaram 26 testes de dados e 21 de carteira em PostgreSQL.

O Firefox detectou a falha do Redoc apesar do HTTP 200. O ajuste em estagio/settings.py fixou a versão 2.1.5. As suítes passaram após a correção. O navegador confirmou o contrato, as 17 operações no Swagger, o login administrativo, as cinco listagens e a saída. O [registro da execução](validacao_ubuntu.md) reúne comandos, versões, erros, correções e resultados. README, matriz, modelagem, manuais e aceite foram atualizados. Permanecem a revisão acadêmica pessoal e a decisão sobre versionamento. Sem commit ou push.

## 22/12/2026 · Identidade do Projeto Primora

A revisão com assistência do Codex adotou **Projeto Primora** como nome do sistema. O painel usa **Administração do Projeto Primora**. A API navegável, o contrato OpenAPI, o Swagger e o Redoc usam **API REST — Projeto Primora**. O manual da API, o título do relatório técnico, a capa SVG e as descrições dos módulos acompanham a identificação. As referências ao cenário de origem e os identificadores técnicos foram preservados.

O modelo local `templates/rest_framework/api.html` estende a base do Django REST Framework e altera apenas o título da aba e a marca na barra de navegação. Os testes existentes passaram a conferir o texto do login, das páginas públicas e do contrato. A revisão não incluiu cargas, alterações de modelos ou mudanças de permissões. Consulte a [verificação no Ubuntu](validacao_ubuntu.md#identidade-das-interfaces).

## 22/12/2026 · Conferência visual pessoal e revisão final

Neidiman Raposo Lima realizou pessoalmente, com sucesso, a conferência visual do login, do painel administrativo, da listagem dos 47 clientes, do Swagger e do Redoc.

Após essa conferência, o plural de ClienteOriginal foi corrigido de “Cliente originais” para “Clientes originais”. O teste administrativo passou a conferir o texto no painel e na listagem de originais. A migração 0002_plural_clientes_originais registra apenas a opção verbose_name_plural. O plano indicou uma única pendência e o sqlmigrate confirmou que não havia SQL de alteração das tabelas. A migração foi aplicada na instância individual da porta 55432, após confirmação do destino.

A revisão final executou check, makemigrations --check --dry-run, migrate --plan, sqlmigrate carteira 0002, migrate carteira 0002 --noinput, showmigrations carteira e migrate --check. Nenhuma migração ficou pendente. O verificador confirmou os totais 5/47/47/91/109 e os 47 vínculos. Passaram os 26 testes do ETL e os 21 da aplicação, estes em SQLite e PostgreSQL.

A revisão do Git incluiu os arquivos rastreados e os novos elegíveis, as regras de exclusão e a busca por credenciais. Os exemplos de configuração geram ou solicitam segredos durante a execução. Os ambientes virtuais, a instância local e as credenciais ficaram fora do conjunto de arquivos para versionamento.
