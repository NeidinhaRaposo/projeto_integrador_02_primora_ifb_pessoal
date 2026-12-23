# API REST — Projeto Primora

[Validação no Ubuntu e comandos Bash](validacao_ubuntu.md) · PostgreSQL 16.15 exclusivo na porta 55432 · 47 testes aprovados em 22/12/2026.

Após a [instalação](retomada_postgresql.md), use `http://127.0.0.1:8000` e mantenha a barra final nas URLs. Requisições e respostas de negócio usam JSON. GET é público. HEAD e OPTIONS são métodos técnicos permitidos. POST, PUT, PATCH e DELETE de negócio exigem `Authorization: Token <valor>`. Somente o POST de emissão recebe usuário e senha sem token prévio. A sessão Django do admin é separada da autenticação da API.

| Caminho | Verbo e contrato |
|---|---|
| /api/auth/token/ | POST com username e password, devolve token |
| /api/clientes/ | GET lista por código, POST cria ficha |
| /api/clientes/{id_cliente}/ | GET, PUT, PATCH e DELETE pelo código textual, por exemplo CLI0001 |
| /api/clientes/bairro/{nome}/ | GET por trecho, desprezando acentos, caixa e espaços redundantes |
| /api/clientes/vendedor/{id_vendedor}/ | GET lista atendida pelo responsável |
| /api/vendedores/ | GET lista a equipe, POST com nome_vendedor |
| /api/vendedores/{id_vendedor}/ | GET, PUT, PATCH e DELETE pelo número do vendedor |
| /api/vendedores/{id_vendedor}/clientes/ | GET mesma carteira pelo caminho do vendedor |
| /api/relatorios/bairros/ | GET retorna bairro e quantidade, do grupo mais numeroso para o menor. Inclui null |
| /api/schema/, /api/docs/ e /api/redoc/ | GET OpenAPI, Swagger UI e Redoc. A interface pode exigir internet para carregar recursos visuais |
| /admin/ | Entrada de equipe com permissões. Cadastros operacionais e três históricos somente para consulta |

## Dados e exemplos

O código do cliente é permanente, aceita até 20 letras ASCII, números, hífens ou sublinhados. O número do vendedor vem do banco. Para criar um responsável, envie `{"nome_vendedor":"Equipe de demonstração"}`. No exemplo de cliente, substitua o número 1 pelo identificador retornado. Use uma base de ensaio para escrita.

```json
{
  "id_cliente": "LOJA-52",
  "razao_social": "Papelaria Horizonte",
  "data_cadastro_normalizado": "2024-04-09",
  "vendedor_id": 1,
  "cnpj_normalizado": "01.234.567/0001-89",
  "telefone_normalizado": "+55 61 98888-4200",
  "email": "cadastro@example.org",
  "cep_normalizado": "01400-012",
  "bairro_normalizado": "Vte Pires"
}
```

Os cinco primeiros campos são obrigatórios na criação. Envie telefone, CEP e documento como texto. A API normaliza o bairro para Vicente Pires, transforma o telefone em (61) 98888-4200 e conserva os zeros iniciais do documento e do CEP. A validação de CNPJ na escrita é estrutural, pois os números fictícios falham no cálculo dos dígitos. PUT recebe uma representação completa e PATCH altera somente os campos enviados. Exemplo de transferência em PATCH: `{"vendedor_id":2}`. Exclusão do vendedor exige carteira vazia.

Combine filtros em GET /api/clientes/ com id_cliente, vendedor_id, cnpj_normalizado e bairro_normalizado. Exemplo `?id_cliente=CLI0001&cnpj_normalizado=84959310341316`. O filtro de bairro faz igualdade de chave, enquanto a rota por nome encontra trechos. A consulta por guara inclui Guará I e II. O filtro exato por guara encontra apenas Guará. Uma busca sem correspondência retorna lista vazia.

## Uso no PowerShell com o servidor em execução

```powershell
$api = 'http://127.0.0.1:8000/api'
$ficha = Invoke-RestMethod "$api/clientes/CLI0001/"
$ficha
Invoke-RestMethod "$api/clientes/vendedor/$($ficha.vendedor_id)/"
Invoke-RestMethod "$api/vendedores/$($ficha.vendedor_id)/clientes/"
$nome = [uri]::EscapeDataString('Aguas Claras')
Invoke-RestMethod "$api/clientes/bairro/$nome/"
Invoke-RestMethod "$api/relatorios/bairros/"
$conta = Get-Credential -Message 'Usuário do Django'
$entrada = @{username=$conta.UserName; password=$conta.GetNetworkCredential().Password} | ConvertTo-Json
$acesso = Invoke-RestMethod "$api/auth/token/" -Method Post -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($entrada))
$headers = @{Authorization="Token $($acesso.token)"}
Invoke-RestMethod "$api/vendedores/" -Headers $headers
Remove-Variable conta,entrada,acesso,headers
```

Em Swagger, use Authorize e o prefixo Token antes da chave. Mantenha os segredos fora de capturas de tela. O ambiente é local. Publicação externa exigiria HTTPS e revisão de segurança.

| HTTP | Interpretação |
|---|---|
| 200, 201 e 204 | Consulta ou atualização, criação e exclusão bem-sucedidas, respectivamente |
| 400 | Validação ou credenciais de emissão inválidas |
| 401 | Escrita sem token ou chave inválida |
| 403 | Operação administrativa sem permissão |
| 404 | Ficha ou vendedor inexistente |
| 409 | Tentativa de excluir responsável com clientes |
