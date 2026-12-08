# Silver atual — snapshots derivados e revisões

A entrega atual mantém a cadeia de snapshots aprovada em `_silver.json`.
O contrato executável continua sendo
[expansion_silver_v1.yaml](../../configs/contracts/expansion_silver_v1.yaml),
com `_source_revision` e `_is_simulated`; não exige a coluna
`_silver_contract_version` do contrato histórico F05.

[apply_revision](../../src/expansion/revisions.py) aceita upserts de linha inteira,
tipados e explicitamente simulados. A maior revisão vence, reenvios idênticos
não alteram o conteúdo e divergência na mesma chave/revisão rejeita a entrada.
Não há exclusão ou expansão da coorte nesta versão.

O pai permanece imutável. Tabelas alteradas são copiadas e recebem MERGE em
área privada; as demais reutilizam os pins do pai. Cada resultado é conferido
com reconstrução independente por anti-join/union, contrato e leitura Delta.
A cadeia de pais exige hashes válidos e ausência de ciclos. Casos afetados e
períodos antigos/novos são registrados, mesmo em alteração só de auxiliar.

[Contrato de eventos](EVENTOS_REVISOES.md), [operação incremental](../silver/INCREMENTAL.md)
e [contrato histórico v2](../historico/mvp/contratos/SILVER_GERENCIADA.md).
