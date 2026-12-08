# Contrato atual — train_base

Norma: entrada `train_base` de [expansion_silver_v1.yaml](../../configs/contracts/expansion_silver_v1.yaml).
Grão e chave: um caso de crédito por `case_id`, não nulo, não negativo e único.
A RAW completa tem 1.526.659 casos; a Bronze temporal e a Silver têm 447.305.

`date_decision` seleciona a janela `[2020-01-01, 2020-10-01)` e é convertida
de string ISO para `date` na Silver, com roundtrip e zero perda. `MONTH` e
`WEEK_NUM` permanecem metadados temporais da fonte; não definem lotes de chegada
no fluxo atual. O `target` aceita somente 0/1 e é separado das features na Gold.

A Silver preserva os campos RAW, os quatro metadados Bronze e acrescenta
`_source_revision=1` e `_is_simulated=false` no snapshot original.
A unidade de análise não comprova identidade global de pessoa.

Desenvolvimento: 259.695 casos; avaliação temporal: 187.610; interseção vazia.
A maturação e disponibilidade histórica do target não foram comprovadas.
[Seleção temporal](../RECORTE_E_LOTES.md), [contrato integrado](EXPANSAO_SILVER_E_ABT.md)
e [contrato histórico](../historico/mvp/contratos/TRAIN_BASE.md).
