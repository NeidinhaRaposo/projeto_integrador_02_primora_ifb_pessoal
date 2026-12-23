# Evidências da versão individual · 22/12/2026

[Validação no Ubuntu e comandos Bash](validacao_ubuntu.md) · PostgreSQL 16.15 exclusivo na porta 55432 · 47 testes aprovados em 22/12/2026.

## Registro anterior no Windows

Windows, Python 3.14.11, pip 26.3, Django 6.1.3, Django REST Framework 3.18.3, drf-spectacular 0.30.0, pandas 3.1.0 e psycopg 3.3.9. O manifesto contém 17 itens diretos ou previamente fixados pelo ETL. A verificação foi feita na .venv local já existente. O ambiente de casa deverá ser criado do zero.

| Verificação | Resultado observado |
|---|---|
| pip check e pip install --no-index --dry-run -r requirements.txt | Dependências atendidas no ambiente existente |
| manage.py check | Sem problemas |
| makemigrations --check --dry-run e migrate --plan em estagio.ensaio | Estado coerente, uma migração de negócio |
| migrate em conexão SQLite transitória | Esquema criado e conferido no processo |
| spectacular --validate --fail-on-warn | Código zero, emissão de token pública no contrato |
| unittest discover -s testes | 26 sucessos |
| manage.py test carteira --settings=estagio.ensaio | 21 sucessos |
| Tratamento e validação sem rede | Seis saídas regeneradas equivalentes às fornecidas em dados/tratados |
| Consulta e reenvio das 47 fichas | 47 respostas HTTP 200 em PUT autenticado |
| Distribuição e auditoria | Dez grupos, 47 clientes, cinco vendedores, 47 originais, 91 transformações e 109 alertas |
| Reimportação e reversão | Alteração e exclusão respeitadas. Falha na última auditoria desfez todo o lote novo |

O reenvio dos clientes foi feito em um banco isolado, sem modificar dados em disco. As consultas regionais foram testadas pela nova implementação portável. As interfaces de documentação responderam HTTP 200. Não houve inspeção visual em navegador, consulta postal ao vivo, validação do servidor PostgreSQL nem publicação. A [retomada](retomada_postgresql.md) inclui a repetição dos testes e duas cargas consecutivas na base pessoal.
