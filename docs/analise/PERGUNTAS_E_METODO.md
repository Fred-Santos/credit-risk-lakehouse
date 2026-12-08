# Análise atual — perguntas, população e método

Política executável: [expansion_analysis_v1.yaml](../../configs/expansion_analysis_v1.yaml).
A análise cobre os 447.305 casos de janeiro–setembro/2020, união das ABTs de
desenvolvimento e avaliação. As 17 fontes já estão integradas. Não há amostragem.

| Produto | Pergunta e denominador | Linhas executadas |
|---|---|---:|
| `monthly` | Volume por mês e target=1 / labels válidas em 0/1 | 9 |
| `coverage` | Casos com fonte / casos do mês, para cada uma das 16 auxiliares | 144 |
| `missingness` | Nulos reais de cada atributo / casos do mês | 1.494 |
| `composition` | Volume e target por segmentos fixados de histórico, produto e educação | 117 |
| `period_compare` | Casos, target e três atributos entre desenvolvimento/avaliação | 2 |

Os 166 atributos entram em completude, inclusive flags e contagens estruturais.
Presença de histórico não significa preenchimento de medidas; ausência não é
zero financeiro. Categorias são códigos mascarados, sem significado inferido.
A política fixa os segmentos antes da execução. São sinalizados grupos com
menos de 500 casos ou 20 positivos; essas flags não são testes de significância.

O numerador observado é 14.757, com 447.305 rótulos válidos, razão de 3,299%.
A maturação e disponibilidade histórica do target não são comprovadas. A razão
é retrospectiva e não representa taxa operacional atual ou causalidade.
A disjunção das ABTs é por caso, sem independência por pessoa comprovada.

A análise acessa explicitamente labels de avaliação para descrição. Não houve
ajuste de imputadores, escalas, vocabulário, modelo ou seleção supervisionada.
Usar este relatório futuramente para escolher modelo/atributos comprometeria a
independência da reserva e exigiria redefinir a avaliação.

SQL independente confere as cinco famílias de agregados contra Silver/ABTs.
Readback compara as tabelas e os arquivos de relatório têm checksums. Somente
agregados pequenos chegam ao driver. Não se usam os 22 meses da análise F07.
[Resultados](PUBLICO_EXPANSAO.md), [execução](EXECUCAO.md) e
[método F07 histórico](../historico/mvp/analise/PERGUNTAS_E_METODO.md).
