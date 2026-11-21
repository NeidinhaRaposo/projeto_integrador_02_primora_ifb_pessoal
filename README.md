# 🌷 Projeto Integrador 02 — Primora

<div align="center">

### 📊 Tratamento, Validação e Organização de Dados Cadastrais

**Bolsa Futuro Digital | Instituto Federal de Brasília (IFB)**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

**🧪 Repositório pessoal de desenvolvimento e testes**

</div>

---

## 🌟 Sobre o projeto

O **Projeto Integrador Primora** tem como objetivo desenvolver uma solução para **tratamento, organização, validação e disponibilização de dados cadastrais** de clientes e vendedores.

Este repositório é utilizado para o desenvolvimento e a validação das rotinas de processamento de dados, preservando os arquivos originais e registrando as alterações realizadas.

A etapa de ETL foi implementada, documentada e integrada ao PostgreSQL.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| 🐍 **Python** | Desenvolvimento das rotinas de processamento e validação |
| 🐼 **Pandas** | Leitura, análise e tratamento dos dados |
| 🐘 **PostgreSQL** | Armazenamento dos dados tratados — integração concluída |
| 🌐 **Django** | Integração com API REST — etapa da equipe |
| 📍 **ViaCEP** | Consulta e conferência de informações de endereços |
| 🧪 **unittest** | Execução dos testes automatizados |
| 🔧 **Git** | Controle de versões |

---

## 📁 Estrutura do projeto

```text
📦 projeto_integrador_02_primora_ifb_pessoal
│
├── 📂 dados
│   ├── 02-clientes_distribuidora_vetor.csv
│   └── 📂 tratados
│       ├── clientes_tratados.csv
│       ├── auditoria_tratamento.csv
│       ├── auditoria_emails.csv
│       ├── auditoria_enderecos.csv
│       └── validacao_ceps.csv
│
├── 📂 scripts
│   ├── analise_inicial.py
│   ├── tratamento_dados.py
│   ├── validar_cnpjs.py
│   ├── consulta_cep.py
│   ├── comparar_enderecos.py
│   └── integracao_postgresql.py
│
├── 📂 testes
│   ├── test_bairros.py
│   ├── test_telefones.py
│   ├── test_datas.py
│   ├── test_cnpjs.py
│   └── test_ceps.py
│
├── 📂 documentacao
│   └── Documentos técnicos de análise, validação,
│       modelagem, integração e testes
│
├── README.md
└── requirements.txt
```

---

## 📊 Processamento dos dados

A base original contém **47 clientes e 11 campos cadastrais**.

As rotinas implementadas realizam padronização e verificação de informações cadastrais.

| Área | Atividade |
|---|---|
| 🏘️ **Bairros** | Padronização de nomes |
| 📱 **Telefones** | Padronização de formatos |
| 📅 **Datas** | Padronização das datas de cadastro |
| 🪪 **CNPJs** | Formatação e validação dos dígitos verificadores |
| 📧 **E-mails** | Identificação de inconsistências |
| 📍 **CEPs** | Consulta e análise de endereços |
| 🏙️ **Cidades e UFs** | Verificação das informações cadastrais |
| 👥 **Vendedores** | Conferência dos responsáveis cadastrados |

---

## 🔎 Resultados das auditorias

### ✅ Alterações registradas

Na revisão realizada em **13/11/2026**, foram identificados:

| Tipo de alteração | Quantidade |
|---|---:|
| 🏘️ Bairros | 33 |
| 📱 Telefones | 25 |
| 📅 Datas | 24 |
| 🪪 Formatação de CNPJs | 9 |
| **📊 Total de alterações** | **91** |

### ⚠️ Inconsistências identificadas

| Verificação | Resultado |
|---|---|
| 🪪 CNPJs | 47 registros com dígitos verificadores inválidos |
| 📧 E-mails | 14 ocorrências registradas na auditoria |
| 🔁 E-mails compartilhados | 4 clientes utilizando um mesmo endereço |
| 🔤 Caracteres não ASCII | 10 endereços de e-mail |
| 📍 Endereços | Auditoria abrangendo os 47 clientes |
| 🗺️ CEPs | Registros ausentes, inválidos, não encontrados e possíveis divergências |

> **🔐 Integridade dos dados:** as inconsistências foram registradas sem substituição automática por informações não confirmadas. A base original permanece preservada.

---

## 🐘 Integração com PostgreSQL

A integração dos dados tratados com o PostgreSQL foi implementada e validada.

**Resultados:**

- 47 clientes inseridos na carga inicial.
- Execuções posteriores sem novas inserções duplicadas.
- Modelagem do banco documentada.
- Procedimentos de integração registrados na documentação técnica.

---

## 🧪 Testes automatizados

Foram implementados **26 testes automatizados**, organizados por funcionalidade.

| Funcionalidade | Quantidade |
|---|---:|
| 🏘️ Bairros | 4 |
| 📱 Telefones | 5 |
| 📅 Datas | 7 |
| 🪪 CNPJs | 5 |
| 📍 CEPs | 5 |
| **Total** | **26** |

**Resultado:** todos os testes executados foram aprovados.

Os testes de CEP utilizam simulações da API ViaCEP, evitando requisições externas durante sua execução.

### ▶️ Executar os testes

```bash
python -m unittest discover -s testes -p "test_*.py" -v
```

---

## 📚 Documentação técnica

Os procedimentos de análise, tratamento, validação, integração e testes estão registrados na pasta `documentacao`.

| Documento | Conteúdo |
|---|---|
| 🔍 [Diagnóstico inicial](documentacao/diagnostico_inicial.md) | Análise inicial da base de dados |
| 🏘️ [Tratamento de bairros](documentacao/tratamento_bairros.md) | Padronização dos bairros |
| 📱 [Tratamento de telefones](documentacao/tratamento_telefones.md) | Padronização dos telefones |
| 📅 [Tratamento de datas](documentacao/tratamento_datas.md) | Padronização das datas |
| 🪪 [Tratamento de CNPJs](documentacao/tratamento_cnpjs.md) | Formatação dos CNPJs |
| 📧 [Validação de e-mails](documentacao/validacao_emails.md) | Análise de inconsistências nos e-mails |
| 📍 [Validação de CEPs](documentacao/validacao_ceps.md) | Consultas e verificações de CEP |
| 🗂️ [Validação de campos cadastrais](documentacao/validacao_campos_cadastrais.md) | Conferência dos demais campos |
| 🧪 [Testes e validação final](documentacao/testes_validacao_final.md) | Registro dos testes e verificações |
| 🧪 [Testes automatizados](documentacao/testes_automatizados.md) | Documentação dos 26 testes |
| 🐘 [Integração PostgreSQL](documentacao/integracao_postgresql.md) | Implementação e validação da integração |
| 🗃️ [Modelagem do banco](documentacao/modelagem_banco.md) | Estrutura e decisões de modelagem |
| 📊 [Relatório técnico do ETL](documentacao/relatorio_tecnico_etl.md) | Consolidação do desenvolvimento e das decisões técnicas |

---

## ▶️ Como executar

Com o ambiente virtual Python ativado, execute os scripts a partir da raiz do projeto.

**1. Tratamento dos dados**

```bash
python scripts/tratamento_dados.py
```

**2. Validação dos CNPJs**

```bash
python scripts/validar_cnpjs.py
```

**3. Consulta de CEPs**

```bash
python scripts/consulta_cep.py
```

**4. Comparação dos endereços**

```bash
python scripts/comparar_enderecos.py
```

**5. Testes automatizados**

```bash
python -m unittest discover -s testes -p "test_*.py" -v
```

As dependências estão relacionadas no arquivo `requirements.txt`.

A integração com PostgreSQL possui documentação específica sobre sua configuração e execução.

---

## 🚀 Situação do desenvolvimento

- [x] Tratamento e padronização dos dados.
- [x] Validação de CEPs, CNPJs e demais campos cadastrais.
- [x] Geração dos arquivos de auditoria.
- [x] Integração dos dados tratados com PostgreSQL.
- [x] Modelagem do banco de dados.
- [x] Implementação e execução de 26 testes automatizados.
- [x] Documentação técnica do ETL.
- [x] Relatório técnico do ETL.
- [ ] Integração com a API desenvolvida em Django — etapa da equipe.
- [ ] Preparação da apresentação final.

---

## 🎓 Instituição

**Instituto Federal de Brasília — IFB**

**Programa Bolsa Futuro Digital**

📌 **Projeto Integrador 02 — Primora**

---

<div align="center">

**🌷 Primora | Organização, qualidade e confiabilidade dos dados**

</div>