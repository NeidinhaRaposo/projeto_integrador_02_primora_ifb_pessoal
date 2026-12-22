# Carteira da Distribuidora Vetor

**Estágio supervisionado individual · Faculdade São Francisco de Assis**

**Única autora humana da implementação individual: Neidiman Raposo Lima.** Houve assistência substancial de IA, inclusive geração de código pelo Codex. Consulte a [declaração de autoria e assistência](documentacao/autoria.md).

A aplicação trata um CSV fictício de clientes, mantém o registro original e as decisões de limpeza e disponibiliza os cadastros por API REST. O responsável comercial pode consultar a carteira por vendedor e a distribuição por bairro. A equipe autorizada confere transformações e alertas pelo admin.

## Resultado em 22/12/2026

Passaram **26 testes do ETL e 21 testes da aplicação individual**. O ensaio em SQLite em memória confirmou 47 originais, 47 clientes, 5 vendedores, 91 transformações e 109 alertas. A persistência e os testes em PostgreSQL ainda precisam de validação no computador pessoal. A busca geográfica não exige extensões.

## Instalação local pelo PowerShell

Use Python 3.14 de 64 bits. A configuração testada neste computador foi 3.14.11. Na raiz do projeto, em ambiente novo, execute os comandos abaixo. Não é necessário mudar a política de execução do Windows.

```powershell
python -m venv .venv
$py = (Resolve-Path .\.venv\Scripts\python.exe).Path
& $py -m pip install -r requirements.txt
& $py -m pip check
& $py -m unittest discover -s testes -v
& $py manage.py check --settings=estagio.ensaio
& $py manage.py test carteira --settings=estagio.ensaio -v 2
```

O ensaio cria uma base transitória no próprio processo de teste. Os dados não sobrevivem ao encerramento. Para uso normal, siga o [roteiro de PostgreSQL](documentacao/retomada_postgresql.md) para criar o papel, as duas bases dedicadas e o arquivo privado `.env.individual`. Depois de conferir o destino, use a sequência abaixo. Em caso de erro, interrompa e registre o resultado.

```powershell
& $py manage.py check
& $py manage.py migrate --plan
& $py manage.py migrate
& $py scripts/tratamento_dados.py
& $py scripts/validar_cnpjs.py
& $py scripts/comparar_enderecos.py
& $py scripts/integracao_postgresql.py
& $py manage.py createsuperuser
& $py manage.py runserver 127.0.0.1:8000
```

Os comandos reutilizam a referência postal local. `scripts/consulta_cep.py` é opcional, acessa o ViaCEP e atualiza a referência. Para reproduzir os números registrados, preserve o CSV de validação distribuído. Abra [Swagger](http://127.0.0.1:8000/api/docs/), [Redoc](http://127.0.0.1:8000/api/redoc/) ou [admin](http://127.0.0.1:8000/admin/).

## Organização da entrega

| Caminho | Conteúdo |
|---|---|
| requisitos/ e dados/ | Enunciados recebidos, entrada original e resultados do ETL |
| scripts/ e testes/ | Tratamento, validação, integração transacional e testes originais |
| estagio/ | Projeto Django, conexão local e perfil em memória |
| carteira/ | Modelos, migração, contratos, administração, recursos da API e testes de aceite |
| documentacao/ | Evidências, decisões e procedimentos de retomada |

## Documentação

- [Matriz de conformidade](documentacao/matriz_conformidade.md) e [manual da API](documentacao/api_estagio.md)
- [MER e DER](documentacao/modelagem_banco.md) e [integração do estágio](documentacao/integracao_estagio.md)
- [Relatório do ETL](documentacao/relatorio_tecnico_etl.md) e [decisões em uma página](documentacao/decisoes_etl.pdf)
- [Diagnóstico inicial](documentacao/diagnostico_inicial.md), [testes](documentacao/testes_automatizados.md) e [validação local](documentacao/validacao_ambiente_estagio.md)
- [Roteiro de retomada](documentacao/retomada_postgresql.md) e [diário](documentacao/diario_desenvolvimento.md)

A entrega individual deve conter apenas os arquivos previstos no inventário do projeto. Cópias privadas, ambientes, credenciais, arquivos temporários e o histórico interno de separação não fazem parte da entrega.
