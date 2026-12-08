# Contratos da entrega atual

Os contratos ativos cobrem as 17 tabelas lógicas de treino Home Credit e a
seleção temporal de 447.305 casos. São normativos os YAMLs executáveis abaixo;
manifestos registram os hashes realmente usados em cada execução.

| Contrato/política | Papel |
|---|---|
| [Catálogo de fontes](../../configs/home_credit_expansion_catalog.yaml) | 32 shards Parquet e dicionário |
| [Política temporal](../../configs/temporal_policy_v1.yaml) | Janelas e seleção de todos os relacionados |
| [Silver](../../configs/contracts/expansion_silver_v1.yaml) | Schemas, chaves, 58 conversões ISO e bloqueios |
| [Origem dos atributos](../../configs/contracts/expansion_feature_sources_v1.yaml) | Classificação dos campos de todas as fontes |
| [Política de atributos](../../configs/expansion_features_v1.yaml) | 16 blocos e agregações retrospectivas |
| [Gold](../../configs/contracts/expansion_gold_v1.yaml) | 166 atributos, metadados, labels e guardas ML |
| [Análise](../../configs/expansion_analysis_v1.yaml) | Dimensões, denominadores e interpretação |

Leia o [contrato integrado Silver/ABTs](EXPANSAO_SILVER_E_ABT.md), o
[dicionário da ABT](ABT.md) e o [protocolo de revisões](EVENTOS_REVISOES.md).

## Grãos

Nível zero: `case_id`; nível um: `case_id/num_group1`; nível dois:
`case_id/num_group1/num_group2`. A [base](TRAIN_BASE.md), a
[estática](TRAIN_STATIC_0.md) e o [histórico de aplicações](TRAIN_APPLPREV_1.md)
são parte desse conjunto, não seu limite. A [tabela de inventário atual](../ESTADO_ATUAL.md#fontes-e-volume)
lista todas as fontes e volumes.

## Contratos preservados para regressão

`home_credit_v1.yaml`, `home_credit_events_v1.yaml`, `silver_initial_v1.yaml`,
`silver_managed_v2.yaml` e `gold_v1.yaml` descrevem o MVP. São mantidos com hashes
e interfaces originais para os testes históricos. O limite de `sample_policy.yaml`,
as 23 datas e a ABT de 19 colunas não governam os produtos atuais.
[Manuais históricos](../historico/mvp/contratos/README.md).
