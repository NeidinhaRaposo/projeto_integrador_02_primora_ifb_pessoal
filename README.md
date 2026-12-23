<a id="inicio"></a>

# 🌷 Projeto Primora

<div align="center">

### 📊 Tratamento, Validação e Organização de Dados Cadastrais

**Estágio Supervisionado em Desenvolvimento Web | Faculdade São Francisco de Assis.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Django REST Framework](https://img.shields.io/badge/Django_REST-A83035?style=for-the-badge)
![OpenAPI](https://img.shields.io/badge/OpenAPI-497D23?style=for-the-badge&logo=openapiinitiative&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

[📄 Relatório em uma página](documentacao/decisoes_etl.pdf) · [🌐 Manual da API](documentacao/api_estagio.md) · [🐧 Validação no Ubuntu](documentacao/validacao_ubuntu.md)

</div>

---

<a id="objetivos"></a>

## 🌟 Sobre o projeto

O **Primora** transforma uma planilha de cadastros em uma carteira de clientes que pode ser consultada por bairro ou vendedor. Cada alteração feita durante o tratamento fica registrada com o valor original e o motivo da mudança.

A Distribuidora Vetor é um cenário fictício de vendas entre empresas. Na base de origem, um mesmo bairro aparece com grafias diferentes. Um relatório que trate cada grafia como uma região separada pode distorcer a distribuição da carteira.

A equipe comercial acompanha **47 clientes** distribuídos entre **5 vendedores**. No painel administrativo, a equipe autorizada pode conferir as **91 transformações** e investigar os **109 alertas** de revisão.

> ✅ **47 de 47 testes passaram no Ubuntu.** Duas cargas consecutivas no PostgreSQL mantiveram os mesmos totais. [Ver resultados](#resultados)

---

<a id="sumario"></a>

## 🧭 Sumário

- **Projeto** · [Objetivos](#objetivos) · [Funcionalidades](#funcionalidades) · [Arquitetura](#arquitetura)
- **Dados** · [Fluxo ETL](#fluxo-etl) · [Estrutura](#estrutura) · [MER e DER](#modelagem)
- **Aplicação** · [API REST](#api) · [Instalação](#instalacao) · [Execução](#execucao)
- **Validação** · [Resultados](#resultados) · [Documentação](#documentacao) · [Autoria e assistência de IA](#autoria)

---

<a id="funcionalidades"></a>

## 🎯 Funcionalidades

- 🔎 **Consulta pública** — pesquise clientes e vendedores, filtre a carteira e veja a distribuição por bairro.
- 🔐 **Operações com token** — cadastre, edite, transfira ou exclua registros comerciais. Para remover um vendedor com clientes, transfira primeiro a carteira.
- 📋 **Administração** — consulte os originais, as transformações e as inconsistências. Os três históricos são somente para leitura.
- 🔄 **Reimportação** — processe a amostra novamente sem sobrescrever edições nem restaurar automaticamente clientes excluídos.

**Busca ou agrupamento?** A pesquisa por `guara` encontra seis clientes de Guará, Guará I e Guará II. O filtro exato por Guará encontra um. O relatório mantém as três regiões separadas e inclui um grupo para o cadastro sem bairro informado.

---

<a id="arquitetura"></a>

## 🏗️ Arquitetura

O ETL e a API usam as mesmas regras de normalização e gravam pelo ORM do Django. O código textual do cliente liga a ficha comercial ao registro de origem, às transformações e aos alertas.

**Python e pandas** leem a base e aplicam regras de tratamento. O **Django ORM** grava o lote no **PostgreSQL** em uma única transação. O **Django REST Framework** oferece as consultas públicas e a escrita autenticada. O **drf-spectacular** gera o contrato OpenAPI para Swagger e Redoc.

O perfil `estagio.ensaio` usa SQLite em memória para testar a aplicação sem acessar o servidor.

<a id="fluxo-etl"></a>

## 🔄 Fluxo ETL

1. **Extrair** — ler as 11 colunas do [CSV original](dados/02-clientes_distribuidora_vetor.csv) como texto, com separador de ponto e vírgula. Assim, os 47 registros mantêm os zeros à esquerda.
2. **Transformar** — padronizar bairros, telefones, datas e CNPJs. O processo gera os [clientes tratados](dados/tratados/clientes_tratados.csv) e a [auditoria das 91 alterações](dados/tratados/auditoria_tratamento.csv).
3. **Conferir** — validar os campos e comparar os endereços com a [referência salva do ViaCEP](dados/tratados/validacao_ceps.csv). Foram registrados 47 alertas de CNPJ, 14 de e-mail, um de bairro ausente e 47 de endereço.
4. **Carregar** — gravar cadastros, vínculos e evidências nas cinco tabelas de negócio. Se uma etapa falhar, a [carga transacional](scripts/integracao_postgresql.py) reverte as gravações do lote.

Um cliente pode ter mais de um alerta. Os conflitos de localização ficam disponíveis para revisão, inclusive os três casos do Areal. Consulte as [decisões técnicas e seus limites](documentacao/relatorio_tecnico_etl.md).

---

<a id="estrutura"></a>

## 🗂️ Estrutura do projeto

- **[`requisitos/`](requisitos/)** · Enunciados e amostra fornecida.
- **[`dados/`](dados/)** · Base de entrada, clientes tratados e evidências de auditoria.
- **[`scripts/`](scripts/)** · Diagnóstico, tratamento, validação, comparação postal e carga.
- **[`estagio/`](estagio/)** · Configurações do Django, rotas principais e perfil de ensaio.
- **[`carteira/`](carteira/)** · Modelos, migração, contratos da API, consultas, admin e testes de aceite.
- **[`testes/`](testes/)** · Testes de normalização e de consulta postal simulada.
- **[`documentacao/`](documentacao/)** · Relatórios, diagramas, evidências, diário e roteiro de retomada.

---

<a id="modelagem"></a>

## 🔗 MER e DER

### Modelo entidade-relacionamento

Cada cliente tem um vendedor responsável. A ligação do cadastro com os registros históricos usa o código da origem e permanece disponível para conferência após uma exclusão.

[![MER da carteira e do histórico do ETL](documentacao/visual/mer.svg)](documentacao/visual/mer.svg)

### Diagrama entidade-relacionamento

As cinco tabelas abaixo correspondem à [migração inicial](carteira/migrations/0001_origem_e_carteira.py). O desenho mostra o esquema validado no PostgreSQL. Selecione a imagem para ampliar ou consulte a [modelagem detalhada](documentacao/modelagem_banco.md).

[![DER com as cinco tabelas, chaves e tipos de dados](documentacao/visual/der.svg)](documentacao/visual/der.svg)

[↑ Voltar ao sumário](#sumario)

---

<a id="api"></a>

## 🌐 API REST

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

---

<a id="instalacao"></a>

## ⚙️ Instalação

### 🐧 Ubuntu

O ambiente validado usa Python 3.14.4, Django 6.1.3, Django REST Framework 3.18.3 e PostgreSQL 16.15. As 17 versões do [arquivo de dependências](requirements.txt) foram instaladas em `.venv314`, preservando a `.venv` anterior.

Para uma instalação nova, siga a [preparação inicial em Bash](documentacao/validacao_ubuntu.md#registro-da-preparação-inicial). A aplicação usa `vetor_estagio_individual` e a suíte usa `test_vetor_estagio_individual`. A instância privada escuta em `127.0.0.1:55432` e precisa ser iniciada após reiniciar o Ubuntu.

<details>
<summary>🪟 Instalação no Windows com PowerShell</summary>


No Windows, abra o PowerShell na raiz do projeto. Use Python 3.14 de 64 bits. Os comandos abaixo usam diretamente o interpretador do ambiente virtual.

```powershell
python -m venv .venv
$py = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $py -m pip install -r requirements.txt
& $py -m pip check
```

As versões estão no [arquivo de dependências](requirements.txt). Para receber a versão individual pelo GitHub privado e configurar o servidor no computador pessoal, siga o [roteiro de retomada](documentacao/retomada_postgresql.md).

</details>

<a id="execucao"></a>

## ▶️ Execução

### Ubuntu com o ambiente preparado

Na raiz do projeto, [inicie a instância privada se estiver parada](documentacao/validacao_ubuntu.md#retomar-o-ambiente-existente). Confira a configuração de `.env.individual` e mantenha senhas e chaves fora do Git.

```bash
source .venv314/bin/activate
python manage.py check
python manage.py migrate --check
python manage.py shell -c "from scripts.conferir_entrega import main; main()"
python manage.py runserver 127.0.0.1:8000 --insecure --noreload
```

O [verificador](scripts/conferir_entrega.py) espera os dados da amostra original. A opção `--insecure` permite servir os arquivos estáticos do Admin com `DEBUG=0` apenas para demonstração local.

Com o servidor ativo, abra o [Admin](http://127.0.0.1:8000/admin/), o [Swagger UI](http://127.0.0.1:8000/api/docs/) ou o [Redoc](http://127.0.0.1:8000/api/redoc/). Para consultar a distribuição por bairro em outro terminal, execute `curl -fsS http://127.0.0.1:8000/api/relatorios/bairros/`.

<details>
<summary>🧪 Repetir os testes no Ubuntu</summary>

Com a instância ativa e a base de testes reservada para a suíte, execute na raiz do projeto.

```bash
.venv314/bin/python -m unittest discover -s testes -v
.venv314/bin/python manage.py test carteira --keepdb --noinput -v 2
```

</details>

<details>
<summary>🪟 Ensaio, carga e execução no Windows</summary>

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

</details>

---

<a id="resultados"></a>

## 🧪 Resultados no Ubuntu

**22/12/2026 · 47 testes aprovados, sem falhas ou casos ignorados.**

- ✅ **ETL** — 26 testes passaram, incluindo a consulta postal simulada. As seis saídas regeneradas coincidiram byte a byte com os arquivos entregues.
- ✅ **Aplicação** — os 21 testes da carteira passaram em PostgreSQL e também em SQLite em memória. A suíte confirmou a preservação de edições na reimportação e a reversão de uma carga interrompida.
- ✅ **Banco de dados** — 24 migrações iniciais e uma [migração de rótulo](carteira/migrations/0002_plural_clientes_originais.py) aplicadas. A conferência cobriu cinco tabelas, os nomes de 30 colunas e a chave estrangeira do vendedor.
- ✅ **Duas cargas consecutivas** — cada rodada manteve 5 vendedores, 47 originais, 47 clientes ativos, 91 transformações e 109 alertas. Os 47 vínculos foram conferidos.
- ✅ **Consultas** — 22 clientes na busca por Águas Claras e 47 no relatório de 10 grupos, incluindo um cliente sem bairro. Os alertas do Areal correspondem a `CLI0010`, `CLI0012` e `CLI0032`.
- ✅ **Interfaces** — contrato OpenAPI validado sem avisos. O Firefox 161.0 confirmou login e saída no Admin, cinco listagens, 17 operações no Swagger e a renderização do Redoc após fixar a versão 2.1.5.

[🐧 Registro do Ubuntu](documentacao/validacao_ubuntu.md) · [📋 Ensaios anteriores](documentacao/validacao_ambiente_estagio.md) · [☑️ Lista de aceite](documentacao/testes_validacao_final.md)

---

<a id="documentacao"></a>

## 📚 Documentação

- **Visão geral** · [Diagnóstico da amostra](documentacao/diagnostico_inicial.md) · [Matriz de conformidade](documentacao/matriz_conformidade.md)
- **Regras de tratamento** · [Bairros](documentacao/tratamento_bairros.md) · [Telefones](documentacao/tratamento_telefones.md) · [Datas](documentacao/tratamento_datas.md) · [CNPJs](documentacao/tratamento_cnpjs.md)
- **Validação** · [CEPs](documentacao/validacao_ceps.md) · [E-mails](documentacao/validacao_emails.md) · [Campos cadastrais](documentacao/validacao_campos_cadastrais.md)
- **Integração** · [Fluxo e reimportação](documentacao/integracao_estagio.md) · [PostgreSQL](documentacao/integracao_postgresql.md) · [Modelo de dados](documentacao/modelagem_banco.md)
- **Operação** · [Manual da API](documentacao/api_estagio.md) · [Catálogo de testes](documentacao/testes_automatizados.md) · [Retomada em casa](documentacao/retomada_postgresql.md)
- **Relatórios** · [Decisões em PDF](documentacao/decisoes_etl.pdf) · [Relatório técnico](documentacao/relatorio_tecnico_etl.md) · [Diário](documentacao/diario_desenvolvimento.md)

---

<a id="autoria"></a>

## 🌷 Autoria e assistência de IA

**Neidiman Raposo Lima** é a única autora humana da implementação individual, desenvolvida para o estágio supervisionado da **Faculdade São Francisco de Assis**.

O Codex, da OpenAI, prestou assistência substancial na análise, geração de código, elaboração de testes, verificação e redação dos documentos. A [declaração de autoria e uso de IA](documentacao/autoria.md) detalha as contribuições e os limites da verificação. A revisão acadêmica e a confirmação das regras institucionais cabem à autora.

<div align="center">
  <a href="#inicio">🌷 Voltar ao início</a>
</div>
