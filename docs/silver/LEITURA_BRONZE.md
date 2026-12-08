# Leitura da Bronze atual

A [Silver](../../src/expansion/silver.py) recebe um `--bronze-id` explícito,
resolve `data/bronze/expansion/<ID>/` e verifica `_bronze.json` com
[verify_committed](../../src/bronze/expansion.py). Não escolhe pasta mais nova
nem combina tabelas de seleções distintas.

A verificação exige identidade, status aprovado, ID derivado, checksums das
saídas e o conjunto completo do catálogo. As 17 tabelas são lidas de
`tables/<nome_lógico>/` e precisam corresponder exatamente ao contrato Silver.
Os shards RAW já foram unidos com schemas idênticos na Bronze temporal.

Cada DataFrame mantém os campos originais e `_source_file`, `_selection_id`,
`_run_id`, `_ingested_at_utc`. A entrada não contém o gate `_READY` nem os nomes
`credit_cases/credit_static/credit_history` do leitor histórico.
A implementação confere novamente a Bronze antes de aprovar a Silver.

```bash
bash scripts/project.sh -m scripts.run_expansion silver --bronze-id "$BRONZE_ID"
```

[Tratamentos](TRATAMENTOS.md), [materialização](DELTA_INICIAL.md),
[evidência E03](../evidencias/E03_SILVER_EXPANSAO.md) e
[leitor F03 histórico](../historico/mvp/silver/LEITURA_BRONZE.md).
