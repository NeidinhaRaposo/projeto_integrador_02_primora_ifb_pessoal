# Relatório técnico · carga da Distribuidora Vetor

**Neidiman Raposo Lima · Faculdade São Francisco de Assis**

[Decisões em uma página](decisoes_etl.pdf) · [Assistência declarada](autoria.md)

## Problema e critérios

Os 47 cadastros fictícios misturam formatos e grafias. Uma agregação por bairro sem tratamento separaria grafias equivalentes. Fundir automaticamente subdivisões apagaria distinções reais. A solução guarda a origem, aplica regras determinísticas nos casos conhecidos e mantém divergências em uma fila de conferência. As decisões são hipóteses do projeto.

A amostra contém 11 colunas. A leitura preserva texto e zeros iniciais. O dicionário de grafias, telefone brasileiro, formatos de data e máscaras fiscais permitem repetir o tratamento. As 91 transformações registradas compreendem 33 alterações de bairro, 25 de telefone, 24 de data e 9 de apresentação de CNPJ. Cada evento informa o código, o campo, o valor original, o resultado e o motivo.

## Revisão humana

Nenhum dos 47 CNPJs passa nos dígitos verificadores. Rejeitar o lote inteiro impediria estudar o cenário fictício. Os números foram preservados e sinalizados. Os 14 alertas de e-mail incluem compartilhamento e caracteres não ASCII. Um cliente não tem bairro. Nenhum bairro foi inventado.

A consulta postal salva reduz dependência de rede e pode envelhecer. Dos 47 endereços, 13 não têm CEP, três são inválidos e três não foram encontrados. Os outros 28 geraram 22 diferenças de detalhamento, três conflitos e três revisões da região do Areal. CLI0010, CLI0012 e CLI0032 permanecem para análise humana. Uma sugestão postal não altera sozinha o bairro.

## Resultado e limites

A carga em memória persistiu durante o ensaio 47 originais, 47 clientes, cinco vendedores, 91 transformações e 109 inconsistências. Dez grupos regionais incluíram um valor ausente. A proteção contra sobrescrita evita perder manutenção feita pela API. Também impede a correção automática de registros divergentes. A autora deve decidir a precedência em qualquer reconciliação futura.

A repetição controlada preservou alterações e exclusões. Uma falha simulada na última etapa reverteu o lote. As consultas externas foram simuladas nos testes. Na validação definitiva, repetir os 47 testes e as duas cargas com PostgreSQL disponível. Consulte as [evidências locais](validacao_ambiente_estagio.md).
