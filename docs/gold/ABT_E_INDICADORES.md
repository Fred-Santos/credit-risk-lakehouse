# Construir as ABTs e os produtos analíticos atuais

O [contrato](../contratos/ABT.md) define duas ABTs retrospectivas: desenvolvimento
com 259.695 casos e avaliação temporal com 187.610. Cada conjunto de features
tem 170 colunas, incluindo 166 atributos; labels ficam separadas. A ABT lógica
unida tem 171 colunas. A fonte é a Silver de 17 tabelas.

## Executar

```bash
bash scripts/project.sh -m scripts.run_expansion audit --silver-id "$SILVER_ID"
bash scripts/project.sh -m scripts.run_expansion gold --silver-id "$SILVER_ID"
# Use o id retornado acima como GOLD_ID.
bash scripts/analysis.sh -m scripts.run_expansion analysis \
  --silver-id "$SILVER_ID" --gold-id "$GOLD_ID"
```

A auditoria é vinculada por hash à Silver. Status aprovado da auditoria significa
que o procedimento terminou, não que os atributos foram aprovados para ML.

## Construção e validação

[features.py](../../src/expansion/features.py) agrega cada auxiliar antes do join,
com médias ponderadas em nível dois e seleção explícita do solicitante.
[gold.py](../../src/expansion/gold.py) confere cada bloco com SQL independente,
as chaves e valores, população, disjunção e união das janelas e readback Delta.
São materializados 16 blocos e quatro tabelas de produtos, com manifesto
`data/gold/expansion/<gold_id>/_gold.json` e pins de todas as fontes.

[analysis.py](../../src/expansion/analysis.py) une as duas ABTs, com acesso
descritivo explícito aos rótulos da avaliação, e produz `monthly`, `coverage`,
`missingness`, `composition` e `period_compare`. O pacote fica em
`data/gold/expansion-analysis/<analysis_id>/`, com cinco Delta, CSVs, relatório
e figuras. [Denominadores e método](../analise/PERGUNTAS_E_METODO.md).

## Custo e consumo

A Gold atual recompõe os blocos e produtos para cada novo snapshot Silver.
A análise também é reconstruída; não se declara atualização seletiva da ABT
por MERGE como na implementação histórica. Retry de um mesmo pacote aprovado
confere identidade e hashes antes de reutilizá-lo.

`open_abt` retorna features por padrão; `open_ml_inputs` bloqueia uso preditivo.
A publicação S3 fixa o conjunto inteiro de 42 Delta e suas dependências.
[Consumo](../PUBLICACAO_E_RECUPERACAO.md), [ABTs executadas](../evidencias/E05_ABTS_TEMPORAIS.md)
e [Gold F06 preservada](../historico/mvp/gold/ABT_E_INDICADORES.md).
