# Qualidade atual e relatórios históricos

A Bronze temporal atual é aprovada por integridade de origem, schema entre
shards, seleção coerente e reconciliação exata após gravação.
[Qualidade Bronze](../QUALIDADE_BRONZE.md) e [reconciliação](../RECONCILIACAO_BRONZE.md).

A Silver aplica contratos completos às 17 tabelas: chaves, domínios, finitude,
referências, 58 conversões ISO sem perda e comparação por célula.
[Contrato atual](../contratos/EXPANSAO_SILVER_E_ABT.md) e
[tratamentos](../silver/TRATAMENTOS.md). A tabela vazia na janela é permitida com schema.

Os JSONs em `results/` e `bronze_results/` com IDs de fevereiro/2026 e os YAMLs
`quality_rules*.yaml` preservam o fluxo anterior. Não representam o aceite da
expansão. Os resultados atuais ficam nos manifestos locais e nas
[evidências E02/E03](../README.md#expansão). Use o
[runner por suíte](../testes/EXECUCAO_E_CI.md), com integrações obrigatórias.
