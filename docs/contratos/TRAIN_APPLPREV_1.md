# Contrato atual — train_applprev_1

Norma: entrada `train_applprev_1` de [expansion_silver_v1.yaml](../../configs/contracts/expansion_silver_v1.yaml).
Os dois shards compõem uma tabela lógica de nível um. Chave:
`case_id/num_group1`, não nula, não negativa e única. Todo caso deve existir na
base; uma ausência de histórico para determinado caso é permitida.

São 6.525.979 linhas RAW e 2.316.343 linhas na Bronze/Silver da janela, cobrindo
377.785 dos 447.305 casos. Não são 2.316.343 empréstimos únicos comprovados:
`num_group1` é índice da fonte. `train_applprev_2` também integra a entrega,
com 5.084.023 linhas de nível dois na janela.

Preservam-se todos os históricos relacionados, sem cortar datas auxiliares na
janela de decisões. A Gold agrega antes do join e usa os campos definidos em
[expansion_features_v1.yaml](../../configs/expansion_features_v1.yaml).
Ausência gera contagens zero e flags false; medidas sem valores continuam nulas.
[Contrato integrado](EXPANSAO_SILVER_E_ABT.md) e
[contrato histórico](../historico/mvp/contratos/TRAIN_APPLPREV_1.md).
