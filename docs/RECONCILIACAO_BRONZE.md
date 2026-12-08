# Reconciliação da Bronze temporal

A comparação executada por [build_temporal_bronze](../src/bronze/expansion.py)
usa [compare_rows](../src/quality/reconcile_bronze.py). É parte obrigatória do
mesmo comando de construção; não exige um segundo aceite manual.

## O que é comparado

Para `train_base`, a referência é a RAW filtrada em `[2020-01-01, 2020-10-01)`.
Para cada uma das 16 auxiliares, é o semi-join da RAW completa com os IDs dessa
base. Inclui campos de negócio e os quatro metadados Bronze, com ordem explícita
de colunas antes de `exceptAll` posicional. Schemas dos shards precisam coincidir.

Após gravar Parquet, o builder compara referência e saída nos dois sentidos,
preservando duplicidades, nulos e tipos, sem cast de negócio. Confere também
contagens e origem dos arquivos. Igualdade de volume sozinha não aprova os valores.

## Aceite e reprodução

O `_bronze.json` registra por tabela as linhas RAW selecionadas, linhas Bronze,
schema, resultado da comparação e validade de proveniência. O pacote só se torna
visível após todas as tabelas aprovadas e nova conferência dos hashes RAW.
Retry verifica ainda os checksums dos arquivos de saída.

A E02 comprovou 17 comparações sem diferenças: 92.174.107 linhas no conjunto e
447.305 casos na base. Não se compara a Bronze temporal com toda a RAW: há
1.079.354 casos da base fora da janela por decisão explícita da política.
[Evidência com contagens por tabela](evidencias/E02_BRONZE_TEMPORAL.md).

```bash
bash scripts/project.sh -m scripts.build_expansion_bronze
```

A comparação célula a célula por chave ocorre posteriormente na
[Silver](silver/TRATAMENTOS.md). O procedimento `--sample`/`--raw` e gate `_READY`
é [histórico](historico/mvp/RECONCILIACAO_BRONZE.md).
