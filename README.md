<a id="inicio"></a>
<div align="center">
  <h1><img src="documentacao/visual/capa.svg" width="100%" alt="🌷 Carteira da Distribuidora Vetor — Estágio supervisionado individual · Faculdade São Francisco de Assis"></h1>
  <img src="documentacao/visual/tecnologias.svg" width="78%" alt="Python 3.14 · pandas · Django · Django REST · PostgreSQL · OpenAPI">
  <p><strong>Do cadastro original à consulta por bairro e vendedor</strong></p>
  <p><a href="documentacao/decisoes_etl.pdf">Relatório em uma página</a> &nbsp; · &nbsp; <a href="documentacao/api_estagio.md">Manual da API</a> &nbsp; · &nbsp; <a href="documentacao/retomada_postgresql.md">Roteiro do PostgreSQL</a></p>
</div>

---

## Sumário

| Conhecer o sistema | Entender os dados | Usar e conferir |
|---|---|---|
| 🎯 [Objetivos](#objetivos) | 🔄 [Fluxo ETL](#fluxo-etl) | ⚙️ [Instalação](#instalacao) |
| 🧭 [Funcionalidades](#funcionalidades) | 🗂️ [Estrutura do projeto](#estrutura) | ▶️ [Execução](#execucao) |
| 🏗️ [Arquitetura](#arquitetura) | 🔗 [MER e DER](#modelagem) | 🧪 [Resultados locais](#resultados) |
| 🌐 [API REST](#api) | 📚 [Documentação](#documentacao) | 🌷 [Autoria e assistência de IA](#autoria) |

<a id="objetivos"></a>
## Objetivos

A Distribuidora Vetor é um cenário fictício de vendas entre empresas. Na base de origem, um mesmo bairro aparece com grafias diferentes. Um relatório que trate cada grafia como uma região separada pode distorcer a distribuição da carteira.

O sistema padroniza os cadastros, preserva os valores recebidos e registra o motivo de cada transformação. A equipe comercial pode consultar os clientes de cada vendedor. A equipe autorizada pode investigar divergências sem perder o histórico.

| Clientes | Vendedores | Transformações | Alertas para revisão |
|:---:|:---:|:---:|:---:|
| **47** | **5** | **91** | **109** |

> **Validação em 22/12/2026** · Os 47 testes locais passaram. As contagens acima foram confirmadas com SQLite em memória. A validação definitiva em **PostgreSQL permanece pendente**.

<a id="funcionalidades"></a>
## Funcionalidades

| Quem utiliza | O que pode fazer |
|---|---|
| Visitante | Consultar clientes e vendedores, filtrar a carteira e ver a distribuição por bairro. |
| Operador com token | Cadastrar, editar, transferir e excluir registros comerciais. Um vendedor com clientes vinculados só pode ser removido após a transferência da carteira. |
| Equipe autorizada no admin | Conferir o cadastro original, as transformações e as inconsistências. Os três históricos são de consulta. |
| Responsável pela importação | Reprocessar a amostra sem sobrescrever edições nem restaurar automaticamente clientes com histórico de importação. |

**Busca ou agrupamento?** A pesquisa por `guara` encontra seis clientes de Guará, Guará I e Guará II. O filtro exato por Guará encontra um. O relatório mantém as três regiões separadas e inclui um grupo para o cadastro sem bairro informado.

---

<a id="arquitetura"></a>
## Arquitetura

O ETL e a API usam as mesmas regras de normalização e gravam pelo ORM do Django. O código textual do cliente liga a ficha comercial ao registro de origem, às transformações e aos alertas.

| Camada | Responsabilidade | Tecnologia |
|---|---|---|
| Entrada | Ler as 11 colunas do CSV e preservar zeros à esquerda. | Python e pandas |
| Tratamento | Aplicar regras determinísticas e comparar os endereços com a referência postal salva. | Python e ViaCEP |
| Persistência | Gravar o lote em uma transação e manter a trilha histórica. | Django ORM e PostgreSQL |
| Serviços | Expor consultas públicas, escrita autenticada e documentação interativa. | Django REST Framework e drf-spectacular |
| Ensaio local | Validar os recursos em uma base transitória sem acessar o servidor. | SQLite em memória |

<a id="fluxo-etl"></a>
## Fluxo ETL

| Etapa | Entrada e processamento | Resultado |
|---|---|---|
| **01 · Extrair** | [CSV original](dados/02-clientes_distribuidora_vetor.csv) lido como texto, com separador de ponto e vírgula. | 47 cadastros de origem preservados. |
| **02 · Transformar** | Padronização de bairros, telefones, datas e CNPJs. | [Clientes tratados](dados/tratados/clientes_tratados.csv) e [91 mudanças justificadas](dados/tratados/auditoria_tratamento.csv). |
| **03 · Conferir** | Validação cadastral e comparação com a [referência de CEPs](dados/tratados/validacao_ceps.csv). | 47 alertas de CNPJ, 14 de e-mail, um de bairro ausente e 47 de endereço. |
| **04 · Carregar** | [Carga transacional](scripts/integracao_postgresql.py) dos cadastros, vínculos e evidências. | Cinco tabelas de negócio. Uma falha no lote reverte as gravações da transação. |

Os 109 alertas representam ocorrências. Um cliente pode ter mais de uma. O ETL mantém para revisão os conflitos de localização, inclusive os três casos do Areal. Consulte as [decisões técnicas e seus limites](documentacao/relatorio_tecnico_etl.md).

<a id="estrutura"></a>
## Estrutura do projeto

| Diretório | Conteúdo |
|---|---|
| [`requisitos/`](requisitos/) | Enunciados e amostra fornecida. |
| [`dados/`](dados/) | Base de entrada, clientes tratados e evidências de auditoria. |
| [`scripts/`](scripts/) | Diagnóstico, tratamento, validação, comparação postal e carga. |
| [`estagio/`](estagio/) | Configurações do Django, rotas principais e perfil de ensaio. |
| [`carteira/`](carteira/) | Modelos, migração, contratos da API, consultas, admin e testes de aceite. |
| [`testes/`](testes/) | Testes de normalização e de consulta postal simulada. |
| [`documentacao/`](documentacao/) | Relatórios, diagramas, evidências, diário e roteiro de retomada. |

<a id="modelagem"></a>
## MER e DER

### Modelo entidade-relacionamento

Cada cliente tem um vendedor responsável. A ligação do cadastro com os registros históricos usa o código da origem e permanece disponível para conferência após uma exclusão.

[![MER da carteira e do histórico do ETL](documentacao/visual/mer.svg)](documentacao/visual/mer.svg)

### Diagrama entidade-relacionamento

As cinco tabelas abaixo correspondem à [migração inicial](carteira/migrations/0001_origem_e_carteira.py). O desenho mostra o esquema previsto para PostgreSQL. Selecione a imagem para ampliar ou consulte a [modelagem detalhada](documentacao/modelagem_banco.md).

[![DER com as cinco tabelas, chaves e tipos de dados](documentacao/visual/der.svg)](documentacao/visual/der.svg)

[↑ Voltar ao sumário](#sumário)

---

<a id="api"></a>
## API REST

O endereço local é `http://127.0.0.1:8000`. As consultas de negócio são públicas. Para criar, atualizar ou excluir registros, obtenha um token e envie o cabeçalho `Authorization: Token <valor>`.

| Método | Caminho | Finalidade |
|---|---|---|
| POST | `/api/auth/token/` | Trocar usuário e senha por um token. |
| GET, POST | `/api/clientes/` | Listar, filtrar e cadastrar clientes. |
| GET, PUT, PATCH, DELETE | `/api/clientes/{id_cliente}/` | Consultar e manter uma ficha pelo código de origem. |
| GET | `/api/clientes/bairro/{nome}/` | Pesquisar por trecho, sem distinguir acentos ou maiúsculas. |
| GET | `/api/relatorios/bairros/` | Contar clientes por bairro, incluindo os sem informação. |
| GET, POST | `/api/vendedores/` | Listar e cadastrar vendedores. |
| GET, PUT, PATCH, DELETE | `/api/vendedores/{id_vendedor}/` | Consultar e manter um vendedor. |
| GET | `/api/clientes/vendedor/{id_vendedor}/` | Obter os clientes do vendedor informado. |
| GET | `/api/vendedores/{id_vendedor}/clientes/` | Acessar a mesma carteira a partir do vendedor. |

O [manual da API](documentacao/api_estagio.md) mostra os campos de entrada, os filtros, as respostas HTTP e exemplos de autenticação.

<a id="instalacao"></a>
## Instalação

No Windows, abra o PowerShell na raiz do projeto. Use Python 3.14 de 64 bits. Os comandos abaixo usam diretamente o interpretador do ambiente virtual.

```powershell
python -m venv .venv
$py = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $py -m pip install -r requirements.txt
& $py -m pip check
```

As versões estão no [arquivo de dependências](requirements.txt). Para receber a versão individual pelo GitHub privado e configurar o servidor no computador pessoal, siga o [roteiro de retomada](documentacao/retomada_postgresql.md).

<a id="execucao"></a>
## Execução

### Ensaio local sem servidor

Na mesma sessão do PowerShell, execute as verificações abaixo. A base do perfil de ensaio existe apenas durante o processo.

```powershell
& $py -m unittest discover -s testes -v
& $py manage.py check --settings=estagio.ensaio
& $py manage.py test carteira --settings=estagio.ensaio -v 2
```

### Ambiente com PostgreSQL

Antes de prosseguir, configure o papel e as bases exclusivas de aplicação e testes conforme o [roteiro](documentacao/retomada_postgresql.md). Use [`.env.example`](.env.example) para preencher o arquivo privado `.env.individual`. Mantenha senhas e chaves fora do Git.

**1. Confira a conexão e o plano de migração.** Se o destino estiver incorreto ou houver erro, interrompa a sequência.

```powershell
& $py manage.py check
& $py manage.py migrate --plan
```

**2. Aplique a migração e processe a amostra.** Os comandos regeneram os CSVs derivados e reutilizam a referência postal salva. O script opcional `consulta_cep.py` atualiza essa referência pela internet e pode mudar os resultados.

```powershell
& $py manage.py migrate
& $py scripts/tratamento_dados.py
& $py scripts/validar_cnpjs.py
& $py scripts/comparar_enderecos.py
& $py scripts/integracao_postgresql.py
```

**3. Confira a suíte e inicie o servidor.** Crie o administrador apenas na primeira execução. O parâmetro `--keepdb` preserva a base exclusiva dos testes.

```powershell
& $py -m unittest discover -s testes -v
& $py manage.py test carteira --keepdb --noinput -v 2
& $py manage.py createsuperuser
& $py manage.py runserver 127.0.0.1:8000
```

Com o servidor ativo, abra [Swagger UI](http://127.0.0.1:8000/api/docs/), [Redoc](http://127.0.0.1:8000/api/redoc/) ou [admin](http://127.0.0.1:8000/admin/). Em outro terminal, consulte a distribuição regional.

```powershell
Invoke-RestMethod 'http://127.0.0.1:8000/api/relatorios/bairros/'
```

---

<a id="resultados"></a>
## Resultados locais

| Verificação realizada em 22/12/2026 | Resultado registrado |
|---|---|
| ETL e validação postal simulada | ✅ 26 de 26 testes passaram |
| Aplicação individual em SQLite em memória | ✅ 21 de 21 testes passaram |
| **Total local** | **47 de 47 testes passaram** |
| Contrato OpenAPI | ✅ Schema validado |
| Migração, duas cargas e repetição da suíte em PostgreSQL | ⏳ Pendentes no computador pessoal |

O ensaio local também confirmou a preservação de edições na reimportação e a reversão de uma carga interrompida. Veja o [registro de evidências](documentacao/validacao_ambiente_estagio.md) e a [lista de aceite final](documentacao/testes_validacao_final.md).

<a id="documentacao"></a>
## Documentação

| Assunto | Leituras |
|---|---|
| Visão geral | [Diagnóstico da amostra](documentacao/diagnostico_inicial.md) · [Matriz de conformidade](documentacao/matriz_conformidade.md) |
| Regras de tratamento | [Bairros](documentacao/tratamento_bairros.md) · [Telefones](documentacao/tratamento_telefones.md) · [Datas](documentacao/tratamento_datas.md) · [CNPJs](documentacao/tratamento_cnpjs.md) |
| Validação | [CEPs](documentacao/validacao_ceps.md) · [E-mails](documentacao/validacao_emails.md) · [Campos cadastrais](documentacao/validacao_campos_cadastrais.md) |
| Integração | [Fluxo e reimportação](documentacao/integracao_estagio.md) · [PostgreSQL](documentacao/integracao_postgresql.md) · [Modelo de dados](documentacao/modelagem_banco.md) |
| Operação | [Manual da API](documentacao/api_estagio.md) · [Catálogo de testes](documentacao/testes_automatizados.md) · [Retomada em casa](documentacao/retomada_postgresql.md) |
| Relatórios | [Decisões em PDF](documentacao/decisoes_etl.pdf) · [Relatório técnico](documentacao/relatorio_tecnico_etl.md) · [Diário](documentacao/diario_desenvolvimento.md) |

<a id="autoria"></a>
## Autoria e assistência de IA

**Neidiman Raposo Lima** é a única autora humana da implementação individual, desenvolvida para o estágio supervisionado da **Faculdade São Francisco de Assis**.

O Codex, da OpenAI, prestou assistência substancial na análise, geração de código, elaboração de testes, verificação e redação dos documentos. A [declaração de autoria e uso de IA](documentacao/autoria.md) detalha as contribuições e os limites da verificação. A revisão acadêmica e a confirmação das regras institucionais cabem à autora.

<div align="center">
  <a href="#inicio">🌷 Voltar ao início</a>
</div>
