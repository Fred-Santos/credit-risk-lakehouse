# Contrato Silver atual — snapshot inicial

A Silver inicial da entrega atual contém 17 tabelas Delta e 92.174.107 linhas,
com os grãos e schemas completos de
[expansion_silver_v1.yaml](../../configs/contracts/expansion_silver_v1.yaml).
A regra integrada está em [EXPANSAO_SILVER_E_ABT](EXPANSAO_SILVER_E_ABT.md#silver).

A Bronze é verificada por identidade/checksums antes da transformação. São
convertidas somente as 58 datas enumeradas no contrato, com ISO estrito e
roundtrip sem perda. Preservam-se tipos restantes, códigos, nulos e proveniência.
Acrescentam-se `_source_revision` bigint e `_is_simulated` boolean.

O aceite exige chaves não nulas/não negativas/únicas, domínios, finitude,
referência à base e cobertura completa da estática principal. Cada tabela Delta
é relida e comparada célula a célula por chave; UUID, versão, schema e linhas
ficam pinados no manifesto. A tabela sem linhas mantém schema e pin próprios.
Qualquer rejeição bloqueia o pacote inteiro, preservando a Bronze.

O pacote original registra versão zero para cada tabela e só aparece por rename
após aprovação conjunta. Isso não é transação Delta global nem ativação S3.
[Execução](../silver/EXECUCAO_INICIAL.md), [revisões](SILVER_GERENCIADA.md)
e [contrato F03 preservado](../historico/mvp/contratos/SILVER_INICIAL.md).
