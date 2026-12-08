# Revisões incrementais da Silver atual

Implementação: [revisions.py](../../src/expansion/revisions.py).
Norma: [contrato de revisões](../contratos/EVENTOS_REVISOES.md).
As 17 tabelas podem receber full-row upserts simulados de casos da coorte.
A v1 não implementa exclusões nem incorporação de casos externos à seleção.

A maior revisão vence e payload contraditório na mesma chave/revisão bloqueia a
escrita. O pai é imutável. Só tabelas alteradas recebem cópia privada e MERGE;
as demais preservam os pins do pai. O resultado é comparado a uma reconstrução
independente por anti-join/union, além dos contratos. Casos afetados e meses
antigos/novos ficam registrados para as derivações seguintes.

```bash
bash scripts/project.sh -m scripts.run_expansion revision-demo --silver-id "$SILVER_ID"
```

A demonstração cria uma correção auxiliar declarada sobre dados reais. O ID
retornado identifica a Silver derivada. Gold e análise precisam ser geradas
novamente para esse ID; não se aplica MERGE seletivo à ABT atual. O fluxo
[run_expansion_delivery.sh](../../scripts/run_expansion_delivery.sh) faz essa
reconstrução e exercita a publicação/histórico dos dois conjuntos.

A E07 comprovou uma linha de features de desenvolvimento alterada e nenhuma
mudança em casos, features de avaliação ou labels. `success=false` na comparação
de igualdade do desenvolvimento é esperado para a correção; as verificações de
propagação aprovam essa diferença intencional. CURRENT termina nos dados originais.

A competição não fornece CDC. Não se afirma estabilidade de índices entre
extrações externas independentes. A implementação de replay por semana,
chegada tardia e reconstrução F04 permanece no
[manual histórico](../historico/mvp/silver/INCREMENTAL.md).
