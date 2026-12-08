# Métricas e observabilidade atuais

A expansão registra contagens exatas em manifestos e mede duração/RSS/temporários
por fase. Não usa estimativa de linhas por amostragem de 2% nem implementa os
alertas de queda de bytes do template antigo. [Métricas atuais](../operacao/METRICAS.md).

Os JSONs `metrics/202602*.json`, `latest_raw_metrics.json` e
`latest_bronze_metrics.json` são saídas históricas do pipeline anterior.
O prefixo `latest` pertence àquela trilha e não indica a execução atual.
Os relatórios vigentes ficam em `artifacts/expansion/` e os pacotes aprovados em
`data/*/expansion*`; todos permanecem locais.

A E07 mediu publicação/recuperação reutilizando snapshots; não é um benchmark
RAW→Gold completo. [Evidência de recursos](../evidencias/E07_PUBLICACAO_EXPANSAO.md).
