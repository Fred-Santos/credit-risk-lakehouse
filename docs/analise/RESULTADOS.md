# Resultados atuais da análise de crédito

A análise executada cobre 447.305 casos em nove meses, de janeiro a setembro/2020,
com 166 atributos retrospectivos derivados das 16 auxiliares. O relatório
completo, tabelas mensais, cobertura por fonte e comparações estão em
[PUBLICO_EXPANSAO.md](PUBLICO_EXPANSAO.md), com evidência em
[E06](../evidencias/E06_PUBLICO_EXPANSAO.md).

| Resultado | Valor executado |
|---|---:|
| Target=1 / rótulos válidos | 14.757 / 447.305 (3,299%) |
| Desenvolvimento | 259.695 casos; 10.643 positivos (4,098%) |
| Avaliação temporal | 187.610 casos; 4.114 positivos (2,193%) |
| Maior volume mensal | Janeiro, 86.750 casos |
| Menor volume mensal | Abril, 8.289 casos |
| Cobertura `train_applprev_1` | 377.785 casos (84,458%) |
| Fonte sem observações na janela | `train_tax_registry_c_1`, schema preservado |

Diferenças de taxas não comprovam melhora de risco ou modelo: composição,
cobertura e maturação podem diferir. Montantes transformados não são moeda
comprovada. As duas populações são disjuntas por caso, não por pessoa demonstrada.
Nenhum modelo foi treinado e `ml_ready=false`.

Na [publicação E07](../evidencias/E07_PUBLICACAO_EXPANSAO.md), uma correção auxiliar
simulada alterou uma linha de features de desenvolvimento, preservando casos,
labels e avaliação. Leituras históricas, rollback, retry e reinício passaram.
CURRENT terminou nos dados originais. Não se chama a alteração artificial de
mudança real de carteira.

Os resultados de 50 mil casos, 22 meses e chegada tardia da primeira entrega
ficam no [relatório F07 histórico](../historico/mvp/analise/RESULTADOS.md).
