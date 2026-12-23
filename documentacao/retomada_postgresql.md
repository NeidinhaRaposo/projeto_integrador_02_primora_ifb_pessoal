# Retomar em casa · Windows, PowerShell e PostgreSQL

[Validação no Ubuntu e comandos Bash](validacao_ubuntu.md) · PostgreSQL 16.15 exclusivo na porta 55432 · 47 testes aprovados em 22/12/2026.

## Registro anterior no Windows

A validação do servidor ainda está pendente. Use uma única janela do PowerShell para manter as variáveis abaixo. Confira cada saída e pare em caso de erro. As bases devem ser exclusivas da versão individual. Não reutilize o banco de projetos anteriores.

## 1. Receber a versão individual pelo GitHub privado

A transferência será feita exclusivamente pelo repositório pessoal privado `NeidinhaRaposo/projeto_integrador_02_primora_ifb_pessoal`, na branch `main`. A cópia local ainda não está no GitHub enquanto o commit e o push não forem concluídos pela autora.

**No computador de origem**, Neidiman confere no GitHub Desktop o repositório e a branch, confirma a visibilidade privada no GitHub e revisa os arquivos em Changes. Deve incluir este roteiro, a migração inicial, os CSVs necessários e o modelo .env.example sem credenciais. Depois de executar o commit e o push, anote o identificador do commit em History.

**Em casa**, entre com a conta autorizada. No GitHub Desktop, clone o repositório pessoal se ainda não houver cópia ou use Fetch origin e Pull origin na main de uma cópia limpa. Confira o mesmo identificador em History, abra o PowerShell na raiz pessoal e prossiga ao passo 2. Se houver modificações locais, preserve-as antes de atualizar.

Como alternativa ao GitHub Desktop **em casa**, os comandos abaixo acessam a mesma origem privada. Execute somente depois do push e compare o identificador exibido com o anotado na origem.

```powershell
$ErrorActionPreference = 'Stop'
$url = 'https://github.com/NeidinhaRaposo/projeto_integrador_02_primora_ifb_pessoal.git'
$raiz = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'projeto_integrador_02_primora_ifb_pessoal'
if (!(Test-Path $raiz)) {
    git clone --branch main $url $raiz
    if ($LASTEXITCODE) { throw 'Falha ao clonar' }
}
Set-Location -LiteralPath $raiz
if ((git remote get-url origin) -ne $url) { throw 'Origem diferente do pessoal' }
if (git status --porcelain) { throw 'Preserve as mudanças locais antes de atualizar' }
git switch main
if ($LASTEXITCODE) { throw 'Falha ao selecionar main' }
git pull --ff-only origin main
if ($LASTEXITCODE) { throw 'Confira o histórico e a conexão' }
git log -1 --oneline
```

## 2. Verificar a raiz e instalar o ambiente privado

Use Python 3.14 de 64 bits. Se a pasta já contiver ambiente ou arquivo privado, confira sua procedência antes de reaproveitar. Não copie a .venv deste computador.

```powershell
if (!(Test-Path .\carteira\migrations\0001_origem_e_carteira.py)) { throw 'Versão errada' }
if (!(Test-Path .\estagio\ensaio.py)) { throw 'Confira a raiz' }
python -V
if (!(Test-Path .venv)) { python -m venv .venv }
$py = (Resolve-Path .\.venv\Scripts\python.exe).Path
$env:PYTHONUTF8 = '1'
& $py -c "import sys; print(sys.executable); assert sys.prefix != sys.base_prefix and sys.version_info[:2] == (3,14)"
if ($LASTEXITCODE) { throw 'Ambiente incorreto' }
& $py -m pip install -r requirements.txt
if ($LASTEXITCODE) { throw 'Instalação incompleta' }
& $py -m pip check
if ($LASTEXITCODE) { throw 'Conflito de pacotes' }
& $py -m unittest discover -s testes -v
if ($LASTEXITCODE) { throw 'Verifique os 26 casos do ETL' }
& $py manage.py test carteira --settings=estagio.ensaio --noinput -v 2
if ($LASTEXITCODE) { throw 'Verifique os 21 casos de carteira' }
```

## 3. Conferir o PostgreSQL do computador pessoal

Se necessário, providencie em casa o [PostgreSQL para Windows](https://www.postgresql.org/download/windows/) com servidor e ferramentas de linha de comando. Use a porta da instância pessoal. Se houver mais de um executável, selecione manualmente o correto em $psql. A busca geográfica dispensa extensão.

```powershell
Get-Service -Name '*postgres*'
$opcoes = @(Get-ChildItem 'C:\Program Files\PostgreSQL\*\bin\psql.exe')
$opcoes.FullName
if ($opcoes.Count -ne 1) { throw 'Selecione manualmente o psql pessoal' }
$psql = $opcoes[0].FullName
$porta = 5432
& $psql --version
& $psql -X -h 127.0.0.1 -p $porta -U postgres -d postgres -W -v ON_ERROR_STOP=1
```

No prompt do psql, confira servidor e colisões. Se as duas últimas consultas não estiverem vazias, não crie nem reutilize os objetos antes de confirmar a origem. Em retomada de uma base que você mesma criou para esta versão, saia com `\q` e retome na configuração.

```sql
SELECT version(), current_user, inet_server_addr(), inet_server_port();
SELECT rolname FROM pg_roles WHERE rolname='vetor_estagio_individual';
SELECT datname FROM pg_database
 WHERE datname IN ('vetor_estagio_individual', 'test_vetor_estagio_individual');
```

Somente na primeira preparação e sem colisões, execute no psql. Escolha uma senha exclusiva no diálogo do comando de senha. A segunda base é reservada aos testes para evitar privilégios amplos no aplicativo.

```text
CREATE ROLE vetor_estagio_individual LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE;
\password vetor_estagio_individual
CREATE DATABASE vetor_estagio_individual OWNER vetor_estagio_individual ENCODING 'UTF8' TEMPLATE template0;
CREATE DATABASE test_vetor_estagio_individual OWNER vetor_estagio_individual ENCODING 'UTF8' TEMPLATE template0;
\q
```

## 4. Configurar o arquivo local

Volte ao PowerShell. Variáveis fornecidas pelo processo têm prioridade sobre .env.individual. Use um terminal limpo e confira apenas os nomes das variáveis abaixo. Não use a senha do administrador postgres no aplicativo.

```powershell
$herdadas = @(Get-ChildItem Env: | Where-Object Name -Match '^(DB_|DJANGO_)')
if ($herdadas.Count) { $herdadas.Name; throw 'Abra uma sessão sem variáveis de outro projeto' }
if (!(Test-Path .env.individual)) {
    & $py -c "from pathlib import Path; from secrets import token_urlsafe; from getpass import getpass; from dotenv import set_key; p=Path('.env.individual'); s=getpass('Senha do papel individual: '); assert s; f=p.open('x',encoding='utf8'); f.write(Path('.env.example').read_text(encoding='utf8').replace('DJANGO_SECRET_KEY=', 'DJANGO_SECRET_KEY='+token_urlsafe(60))); f.close(); set_key(str(p),'DB_PASSWORD',s); set_key(str(p),'DB_PORT','$porta')"
    if ($LASTEXITCODE) { throw 'Confira localmente os campos da configuração' }
}
if (Test-Path .git) { git check-ignore -v .env.individual .venv/pyvenv.cfg }
```

## 5. Confirmar a conexão e conferir a migração independente

```powershell
& $py manage.py check
if ($LASTEXITCODE) { throw 'Corrija a configuração' }
& $py manage.py shell -c "from django.db import connection as c; d=c.settings_dict; assert c.vendor=='postgresql' and d['HOST']=='127.0.0.1' and d['PORT']=='$porta' and d['NAME']==d['USER']=='vetor_estagio_individual'; q=c.cursor(); q.execute('SELECT current_database(),current_user,inet_server_port()'); print(q.fetchone()); q.execute('SELECT datname,pg_get_userbyid(datdba) FROM pg_database WHERE datname IN (%s,%s)',[d['NAME'],'test_'+d['NAME']]); r=q.fetchall(); print(r); assert len(r)==2 and all(x[1]==d['USER'] for x in r)"
if ($LASTEXITCODE) { throw 'Destino ou proprietário incorreto' }
& $py manage.py makemigrations --check --dry-run --noinput
if ($LASTEXITCODE) { throw 'Modelos e migrações divergentes' }
& $py manage.py showmigrations carteira
& $py manage.py migrate --plan
if ($LASTEXITCODE) { throw 'Confira o plano e a conexão' }
```

Espere carteira.0001_origem_e_carteira e as migrações internas do Django e de tokens. Em banco vazio, a migração estará desmarcada. Pare se encontrar tabelas estranhas, erros ou avisos de histórico inacessível. Prossiga somente depois de conferir o plano.

```powershell
& $py manage.py migrate --noinput
if ($LASTEXITCODE) { throw 'Migração interrompida' }
& $py manage.py showmigrations carteira
& $py manage.py migrate --check
if ($LASTEXITCODE) { throw 'Migrações pendentes' }
& $py manage.py spectacular --validate --fail-on-warn --file .venv/openapi.yaml
if ($LASTEXITCODE) { throw 'Confira o schema' }
```

## 6. Regenerar os derivados e conferir duas cargas

Preserve quaisquer edições manuais dos derivados antes de regenerá-los. Use os dados da entrega sem alterações e a referência postal local. Não execute consulta_cep.py para este ensaio reprodutível.

```powershell
if (!(Test-Path .\dados\tratados\validacao_ceps.csv)) { throw 'Falta a referência postal' }
foreach ($etapa in 'tratamento_dados','validar_cnpjs','comparar_enderecos') {
    & $py ".\scripts\$etapa.py"
    if ($LASTEXITCODE) { throw "Falha na etapa $etapa" }
}
if (Test-Path .git) { git diff --stat -- dados }
```

Na primeira rodada use a base individual sem outros clientes. Investigue qualquer divergência de dados antes da carga. Não faça limpeza automática.

```powershell
foreach ($rodada in 1,2) {
    & $py scripts/integracao_postgresql.py
    if ($LASTEXITCODE) { throw "Erro na carga $rodada" }
    & $py manage.py shell -c "from carteira.models import Vendedor,ClienteOriginal,Cliente,Auditoria,Inconsistencia; t=[m.objects.count() for m in (Vendedor,ClienteOriginal,Cliente,Auditoria,Inconsistencia)]; print(t); assert t==[5,47,47,91,109]; a=set(Inconsistencia.objects.filter(tipo_inconsistencia__startswith='verificar_regiao_areal').values_list('id_cliente',flat=True)); print(a); assert a=={'CLI0010','CLI0012','CLI0032'}"
    if ($LASTEXITCODE) { throw 'Investigue os totais e os alertas' }
}
```

## 7. Repetir toda a suíte individual e abrir o servidor

Não defina estagio.ensaio nesta etapa. O banco test_vetor_estagio_individual precisa ser exclusivo do executor de testes. O parâmetro --keepdb mantém esse banco após a suíte.

```powershell
& $py -m unittest discover -s testes -v
if ($LASTEXITCODE) { throw 'Falha no ETL' }
& $py manage.py test carteira --keepdb --noinput -v 2
if ($LASTEXITCODE) { throw 'Falha na aplicação com PostgreSQL' }
```

Conferir 26 e 21 sucessos, sem casos ignorados. O ETL usa os arquivos locais e os testes de carteira usam PostgreSQL. Crie o administrador uma vez. Nas próximas execuções inicie somente o servidor.

```powershell
& $py manage.py createsuperuser
& $py manage.py runserver 127.0.0.1:8000
```

Abra /admin/, /api/docs/ e /api/redoc/ no endereço informado. Em outro PowerShell siga o [manual da API](api_estagio.md). Confira 22 clientes em Aguas Claras por trecho, dez grupos incluindo um ausente, a soma 47 e os vínculos. Termine o servidor com Ctrl+C. Registre versões, resultados das duas cargas, testes e erros no [diário](diario_desenvolvimento.md), sem senhas ou tokens. Havendo Git, confira `git status -sb` e `git diff --check`. Nenhum commit ou push automático.
