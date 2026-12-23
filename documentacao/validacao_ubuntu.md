# Validação individual no Ubuntu · 22/12/2026

A execução partiu de `main` em `0b0afcd`. Neidiman Raposo Lima permanece a única autora humana. O Codex auxiliou na preparação, na execução, no verificador, na correção do Redoc e na documentação. O [roteiro do Windows](retomada_postgresql.md) e os registros anteriores continuam disponíveis.

## Retomar o ambiente existente

Execute na raiz pessoal em Bash. A instância privada fica em `.resguardo-local/pg16`, fora do Git. Ela usa a porta **55432** e não inicia automaticamente com o Ubuntu. A porta 5432 pertence ao serviço preexistente. O serviço aceitou conexões, mas o catálogo exigiu autenticação administrativa. Nenhum banco dele foi usado ou modificado.

```bash
py=.venv314/bin/python
controle=/usr/lib/postgresql/16/bin/pg_ctl
"$controle" -D .resguardo-local/pg16 status
# Somente se a instância privada estiver parada, inicie-a.
"$controle" -D .resguardo-local/pg16 status >/dev/null || "$controle" -D .resguardo-local/pg16 -l "$PWD/.resguardo-local/servidor.log" -w start
$py manage.py check
$py manage.py migrate --check
$py manage.py shell -c "from scripts.conferir_entrega import main; main()"
# O servidor local de demonstração fornece também os estilos do Admin com DEBUG=0.
$py manage.py runserver 127.0.0.1:8000 --insecure --noreload
```

Use apenas em loopback para desenvolvimento. Abra [Admin](http://127.0.0.1:8000/admin/), [Swagger](http://127.0.0.1:8000/api/docs/) e [Redoc](http://127.0.0.1:8000/api/redoc/). O navegador precisa de acesso aos recursos do CDN. Para encerrar, use Ctrl+C e, quando terminar de usar a instância, `"$controle" -D .resguardo-local/pg16 -m smart -w stop`.

## Registro da preparação inicial

Os blocos seguintes documentam a primeira instalação. **Não os repita sobre a instalação pronta.** Verifique previamente a raiz, a origem, a ausência dos diretórios novos, a disponibilidade da porta e o ambiente do processo. Variáveis DB_ e DJANGO_ prevalecem sobre o arquivo privado.

```bash
git status -sb
git log -1 --oneline
git check-ignore .venv314/pyvenv.cfg .env.individual .resguardo-local/pg16
printenv | cut -d= -f1 | grep -E '^(DB_|DJANGO_)'
pg_lsclusters
pg_isready -h 127.0.0.1 -p 5432
pg_isready -h 127.0.0.1 -p 55432
python3.14 -m venv .venv314
.venv314/bin/python -m pip install --no-cache-dir -r requirements.txt
set -e
py=.venv314/bin/python
$py -m pip --version
$py -m pip check
$py -m pip install --no-cache-dir --no-index --dry-run -r requirements.txt > .venv314/deps.log
$py -m unittest discover -s testes
export DJANGO_SETTINGS_MODULE=estagio.ensaio
$py manage.py check
$py manage.py makemigrations --check --dry-run --noinput
$py manage.py spectacular --validate --fail-on-warn --file .venv314/ensaio.yaml
$py manage.py test carteira --noinput
```

Ubuntu 26.04.1 LTS, Python 3.14.4, pip 25.1.1, 17 versões fixadas atendidas, sem conflitos. A instalação isolada não localizou certifi. A repetição com rede autorizada instalou o manifesto sem alterar versões. O aviso de cache indisponível não impediu a verificação. A `.venv` 3.12.3 anterior foi preservada. Os 26 testes de dados e os 21 em memória passaram antes e depois do ajuste do Redoc.

### Regeneração sem sobrescrever CSVs

```bash
mkdir -p .venv314/ensaio/scripts
cp -r dados .venv314/ensaio/
cp scripts/{tratamento_dados,validar_cnpjs,comparar_enderecos}.py .venv314/ensaio/scripts/
for etapa in tratamento_dados validar_cnpjs comparar_enderecos; do
  .venv314/bin/python .venv314/ensaio/scripts/$etapa.py > .venv314/$etapa.log
done
diff -qr dados .venv314/ensaio/dados
```

Seis saídas idênticas byte a byte. O ensaio usou a referência postal salva, sem chamar ViaCEP.

### Instância exclusiva do PostgreSQL 16.15

Em uma nova sessão Bash, sem o perfil de ensaio, a preparação inicial usou estes comandos. Prossiga somente em uma pasta inédita e com as duas consultas de colisão vazias. O cliente do sistema era psql 18.7. A inicialização usou os binários da versão 16.

```bash
set -eu
umask 077
export PATH=/usr/lib/postgresql/16/bin:$PATH
mkdir .resguardo-local
initdb -D .resguardo-local/pg16 --encoding=UTF8 --locale=C.UTF-8 --auth-local=peer --auth-host=scram-sha-256
cat >> .resguardo-local/pg16/postgresql.conf <<'PG'
# Instância privada do estágio, com socket abstrato local do Linux.
listen_addresses = '127.0.0.1'
port = 55432
unix_socket_directories = '@vetor_estagio_individual'
PG
pg_ctl -D .resguardo-local/pg16 -l "$PWD/.resguardo-local/servidor.log" -w start
psql -X -h @vetor_estagio_individual -p 55432 -d postgres -v ON_ERROR_STOP=1 -c "SHOW data_directory" -c "SELECT rolname FROM pg_roles WHERE rolname='vetor_estagio_individual'" -c "SELECT datname FROM pg_database WHERE datname IN ('vetor_estagio_individual','test_vetor_estagio_individual')"
```

A conexão administrativa de alto nível do psycopg tentou resolver o socket abstrato como DNS. A conexão direta da libpq reconheceu o endereço Linux. O bloco usa autenticação local peer e gera segredos sem exibi-los. O aplicativo usa TCP com SCRAM. O diretório privado tem modo 700 e o arquivo de ambiente tem modo 600. Nunca publique os dois.

```bash
set -eu
umask 077
py=.venv314/bin/python
$py - <<'PY'
"""Prepara somente a instância privada recém-criada."""
from pathlib import Path
from secrets import token_urlsafe
import psycopg
from psycopg import sql
nome='vetor_estagio_individual'
bases=[nome,'test_'+nome]
with psycopg.Connection(psycopg.pq.PGconn.connect(b'host=@vetor_estagio_individual port=55432 dbname=postgres')) as c:
    c.autocommit=True
    assert Path(c.execute('SHOW data_directory').fetchone()[0])==Path('.resguardo-local/pg16').resolve()
    assert not c.execute('SELECT 1 FROM pg_roles WHERE rolname=%s',[nome]).fetchall()
    assert not c.execute('SELECT 1 FROM pg_database WHERE datname=ANY(%s)',[bases]).fetchall()
    # A abertura exclusiva impede substituir segredos já cadastrados.
    senha=token_urlsafe(48)
    with open('.env.individual','x') as f:
        f.write(Path('.env.example').read_text().replace('5432','55432').replace('DJANGO_SECRET_KEY=', 'DJANGO_SECRET_KEY='+token_urlsafe(60)).replace('DB_PASSWORD=', 'DB_PASSWORD='+senha))
    verificador=c.pgconn.encrypt_password(senha.encode(),nome.encode(),b'scram-sha-256').decode()
    c.execute(sql.SQL('CREATE ROLE vetor_estagio_individual LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD {}').format(sql.Literal(verificador)))
    for banco in bases:
        c.execute(sql.SQL("CREATE DATABASE {} OWNER vetor_estagio_individual ENCODING 'UTF8' TEMPLATE template0").format(sql.Identifier(banco)))
PY
set -eu
py=.venv314/bin/python
$py manage.py check
$py manage.py shell -c "
from django.db import connection as c
import psycopg
d=c.settings_dict
n='vetor_estagio_individual'
assert c.vendor=='postgresql' and (d['HOST'],d['PORT'],d['NAME'],d['USER'])==('127.0.0.1','55432',n,n)
for base in [n,'test_'+n]:
    with psycopg.connect(host=d['HOST'],port=d['PORT'],dbname=base,user=n,password=d['PASSWORD']) as banco:
        r=banco.execute('SELECT current_database(),current_user,inet_server_port(),pg_get_userbyid(datdba),pg_encoding_to_char(encoding) FROM pg_database WHERE datname=current_database()').fetchone()
        print(r)
        assert r==(base,n,55432,n,'UTF8')
        assert not banco.execute('SELECT tablename FROM pg_tables WHERE schemaname NOT IN (\'pg_catalog\',\'information_schema\')').fetchall()
        assert banco.execute('SELECT rolcanlogin,rolsuper,rolcreatedb,rolcreaterole,rolreplication,rolbypassrls FROM pg_roles WHERE rolname=current_user').fetchone()==(True,False,False,False,False,False)
"
$py manage.py makemigrations --check --dry-run --noinput
$py manage.py showmigrations carteira
$py manage.py migrate --plan | grep -E '^[a-z]'
```

As duas bases estavam vazias, em UTF-8, pertencentes a `vetor_estagio_individual`. O papel permite login. Não possui privilégios de superusuário, criação de bancos ou papéis, replicação ou dispensa das políticas de linhas. O plano continha apenas as migrações internas, tokens e carteira. A migração de negócio estava desmarcada.

### Migrações, importações consecutivas e testes

Após a revisão do plano, a execução usou a base principal vazia e a base de teste reservada. O verificador pressupõe a amostra original sem alterações manuais. A opção `--keepdb` mantém a estrutura de teste. A suíte pode limpar dados nessa base, que é exclusiva do executor.

```bash
set -eu
py=.venv314/bin/python
$py manage.py migrate --noinput
$py manage.py showmigrations carteira
$py manage.py migrate --check
$py manage.py spectacular --validate --fail-on-warn --file .venv314/openapi.yaml
for rodada in 1 2; do
  echo "Rodada $rodada"
  $py scripts/integracao_postgresql.py > ".venv314/carga$rodada.log"
  $py manage.py shell -c "from scripts.conferir_entrega import main; main()"
done
$py -m unittest discover -s testes
$py manage.py test carteira --keepdb --noinput
```

| Conferência | Primeira carga | Segunda carga |
|---|---:|---:|
| Vendedores | 5 | 5 |
| Originais | 47 | 47 |
| Clientes ativos | 47 | 47 |
| Transformações | 91 | 91 |
| Alertas | 109 | 109 |
| Clientes ligados a vendedores | 47 | 47 |
| Grupos de bairro | 10 | 10 |
| Sem bairro | 1 | 1 |
| Águas Claras por trecho | 22 | 22 |

Nas duas rodadas, a soma regional foi 47. Os alertas do Areal corresponderam a CLI0010, CLI0012 e CLI0032. A segunda carga manteve os 47 clientes. O [verificador](../scripts/conferir_entrega.py) comparou os nomes de 30 colunas e a chave estrangeira de vendedor nas cinco tabelas. As 24 migrações foram aplicadas, sem pendências. O OpenAPI foi validado sem avisos. Passaram 26 testes de ETL e 21 de carteira no PostgreSQL, sem casos ignorados. A suíte inclui autenticação, operações de escrita, preservação de edições e reversão transacional.

## Interfaces e autenticação

O Firefox 161.0 em modo sem janela abriu o Admin, o Swagger e o Redoc. O primeiro Redoc respondeu HTTP 200 com corpo visual vazio. O console acusou uso de `import.meta` em script clássico. A configuração `REDOC_DIST` em [settings.py](../estagio/settings.py) passou de `latest` para 2.1.5. Após a correção, o navegador mostrou as quatro seções do contrato e 17 operações no Swagger. A segunda tentativa de iniciar o controlador encontrou a porta ocupada pelo processo do primeiro ensaio. A verificação reutilizou esse processo local e o encerrou ao final.

Na instalação privada, o ORM criou `admin_estagio` com `create_superuser` após confirmar o destino e a ausência de usuários. A senha inicial aleatória ficou em arquivo local de modo 600 dentro do diretório privado. Para definir sua própria senha sem consultar a inicial, use `.venv314/bin/python manage.py changepassword admin_estagio`. Em uma instalação nova, use `.venv314/bin/python manage.py createsuperuser` uma única vez.

O teste local usou `geckodriver --port 4449`, o servidor de demonstração indicado acima e um auxiliar transitório em `.venv314/interfaces.py`. Um perfil separado enviou o formulário de login, abriu as cinco listas e encerrou a sessão. O login retornou 302 e a saída retornou 200. As listas exibiram 47 clientes, 5 vendedores, 47 originais, 91 auditorias e as primeiras 100 das 109 inconsistências. A verificação examinou o DOM e os retornos HTTP. A conferência visual pessoal posterior está registrada no [diário](diario_desenvolvimento.md).

Com o servidor ativo, estas consultas Bash reproduzem as leituras feitas por HTTP no Python.

```bash
for rota in clientes/ vendedores/ clientes/bairro/Aguas%20Claras/ relatorios/bairros/; do
  curl -fsS "http://127.0.0.1:8000/api/$rota" | .venv314/bin/python -c 'import json,sys; print(len(json.load(sys.stdin)))'
done
```

Resultados em ordem de consulta — 47, 5, 22 e 10. Escritas autenticadas foram exercitadas na suíte isolada. Para a revisão final, use `git status -sb`, `git diff --check` e confira a [lista de aceite](testes_validacao_final.md). A revisão pessoal e a confirmação das orientações acadêmicas cabem a Neidiman.

## Identidade das interfaces

Em 22/12/2026, após a revisão dos títulos, a verificação repetiu os comandos abaixo na raiz do projeto com a instância privada ativa.

```bash
py=.venv314/bin/python
$py -m unittest discover -s testes
$py manage.py test carteira --settings=estagio.ensaio --noinput
$py manage.py check
$py manage.py shell -c "from scripts.conferir_entrega import main; main()"
$py manage.py makemigrations --check --dry-run --noinput
$py manage.py spectacular --validate --fail-on-warn --file .venv314/openapi.yaml
$py manage.py test carteira --keepdb --noinput
```

Passaram 26 testes do ETL e 21 de aplicação. A mesma suíte de aplicação passou em SQLite e PostgreSQL. O Django não detectou mudanças nos modelos. O contrato OpenAPI 3.0.3 passou sem avisos. A conferência de leitura manteve os totais 5/47/47/91/109, os 47 vínculos e os resultados regionais anteriores.

Com `$py manage.py runserver 127.0.0.1:8017 --noreload --insecure` e `geckodriver --port 4467`, o Firefox 161.0 verificou o título da aba, o texto visível e a presença de folhas de estilo. O login mostrou **Administração do Projeto Primora**. As listas de clientes e vendedores exibiram **API REST — Projeto Primora** na barra de navegação. O Swagger carregou 17 operações e o Redoc exibiu o contrato com esse mesmo título. Esta rodada usou as páginas públicas, sem nova autenticação na base principal.
