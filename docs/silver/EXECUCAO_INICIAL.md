# Executar a Silver atual

Entrypoint: [scripts.run_expansion](../../scripts/run_expansion.py), fase `silver`.
Recebe a Bronze temporal aprovada, usa o perfil de 8 GiB em JVM nova e retorna
um recibo JSON. O [README](../../README.md#2-construir-silver-auditar-atributos-e-gerar-as-abts)
encadeia os IDs entre as fases.

```bash
bash scripts/project.sh -m scripts.run_expansion silver --bronze-id "$BRONZE_ID"
```

O recibo contém `phase`, `id`, `status`, `reused`, `runtime` e `heap_bytes`.
Use `id` como `SILVER_ID`. O diretório de execução é
`artifacts/expansion/runs/<run>/`, com configuração e `receipt.json`.
O pacote aprovado fica em `data/silver/expansion/<id>/_silver.json`.

A execução confere Bronze, conjunto de 17 fontes e schemas; converte as 58 datas;
valida chaves/domínios/relações; grava e reconcilia cada Delta; verifica novamente
a Bronze e promove o pacote. Uma falha preserva `_progress.json` privado e
não promove o pacote parcial. Um destino aprovado só é reutilizado após
verificação de identidade e checksums.

Após a Silver, execute `audit --silver-id "$SILVER_ID"` antes de `gold`.
A auditoria registra as limitações temporais, sem aprovar ML.
[Tratamentos](TRATAMENTOS.md), [Delta](DELTA_INICIAL.md),
[evidência E03](../evidencias/E03_SILVER_EXPANSAO.md) e
[CLI F03 preservado](../historico/mvp/silver/EXECUCAO_INICIAL.md).
