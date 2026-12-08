# Contrato Gold atual — duas ABTs retrospectivas

Norma: [expansion_gold_v1.yaml](../../configs/contracts/expansion_gold_v1.yaml).
Regras de origem/agregação:
[expansion_features_v1.yaml](../../configs/expansion_features_v1.yaml).
O [contrato integrado](EXPANSAO_SILVER_E_ABT.md) detalha temporalidade e aceitação.

## População, grão e schema

| Produto | Decisão | Linhas de features e de labels |
|---|---|---:|
| Desenvolvimento | `[2020-01-01, 2020-06-01)` | 259.695 |
| Avaliação temporal | `[2020-06-01, 2020-10-01)` | 187.610 |

Cada produto tem uma linha por `case_id`. A interseção é vazia e a união cobre
447.305 casos. Não se afirma independência por pessoa. Features têm 170 colunas:
`case_id`, `date_decision`, `MONTH`, `WEEK_NUM` e 166 atributos. Labels têm
`case_id/target`; a ABT lógica unida tem 171 colunas.

## Atributos e ausências

As 16 auxiliares geram um bloco por caso antes do join. Fontes de nível dois
são agregadas primeiro por caso/grupo e depois por caso, com médias ponderadas
pelas contagens não nulas. SQL independente confere os agregados.
Atributos do solicitante em `train_person_1` usam índice zero. Moda ignora nulos
e desempata por código lexical. Ausência gera flags false e contagens zero;
medidas sem observação preenchida continuam nulas. Zero observado é preservado.

O dicionário completo de cada atributo, tipo, origem, agregação, unidade e regra
de nulo está na lista `features` do contrato Gold. Montantes transformados não
são declarados moeda ou exposição financeira atual. Os demais campos permanecem
na Silver conforme o catálogo de origem; não são excluídos dos dados brutos.

## Leitura e limites

`open_abt` abre features por padrão. Labels de avaliação exigem opt-in duplo.
`open_ml_inputs` bloqueia ML: `eligible_predictors=[]` e `ml_ready=false`.
Disponibilidade histórica e maturação do target continuam pendentes. Não houve
ajuste de imputação, escala, vocabulário, seleção supervisionada ou modelo.

A Gold publica 16 blocos e quatro tabelas de produtos. A análise acrescenta
cinco tabelas, detalhadas em [método analítico](../analise/PERGUNTAS_E_METODO.md).
[Execução](../gold/ABT_E_INDICADORES.md) e
[contrato histórico de 19 colunas](../historico/mvp/contratos/ABT.md).
