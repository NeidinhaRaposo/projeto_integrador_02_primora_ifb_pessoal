# PostgreSQL do estágio individual

[Validação no Ubuntu e comandos Bash](validacao_ubuntu.md) · PostgreSQL 16.15 exclusivo na porta 55432 · 47 testes aprovados em 22/12/2026.

## Registro anterior no Windows

Siga o [roteiro verificado quanto à sintaxe](retomada_postgresql.md) e o [fluxo de carga](integracao_estagio.md). A conexão de produção local usa psycopg 3, arquivo privado .env.individual, cinco segundos de espera para abertura da conexão e banco vetor_estagio_individual. A base de testes é test_vetor_estagio_individual. Não há dependência de unaccent, pois Cliente.save materializa a chave de pesquisa geográfica.

O banco real não foi criado neste computador. Só foram validados em memória a migração carteira.0001_origem_e_carteira, os vínculos, a carga transacional, a retenção das alterações e o comportamento da API. PostgreSQL e SQLite podem diferir quanto a tipos, comprimentos, ordenação e restrições. A conferência final requer a repetição documentada das duas cargas e da suíte no computador pessoal.

A documentação e o código SQL das fases de Neidiman anteriores à aplicação individual permanecem no histórico pessoal. O novo projeto não depende da estrutura de outro sistema.
