# Métricas e capacidade atuais

A expansão foi medida por fase com
[measure_resources.py](../../scripts/measure_resources.py). O perfil executado
é `local[2]`, driver de 8 GiB, em host Linux/WSL com cerca de 15,46 GiB visíveis.
Esses resultados são observações daquela execução, não mínimos garantidos.

| Métrica | Escopo e interpretação |
|---|---|
| Casos | 447.305 na base selecionada, sem contar observações como pessoas |
| Linhas Bronze/Silver | 92.174.107 somadas entre 17 tabelas |
| Features | 166 atributos retrospectivos; 170 colunas por conjunto |
| Publicação | 42 tabelas Delta por conjunto aprovado |
| RSS Silver | Pico amostrado da árvore de 9,59 GiB |
| RSS Gold | 5,11 GiB na construção original E05 |
| Publicação/recuperação | 243,273 s e RSS 4,91 GiB, reutilizando snapshots locais |
| Consumo independente | 55,964 s e RSS 1,91 GiB |
| Objetos de tabelas retidos em E07 | 471 objetos; 1.291.030.660 bytes em duas publicações |

RSS soma processos, inclui memória fora do heap e pode contar páginas
compartilhadas. A amostragem pode perder picos. Temporários medidos não incluem
todos os dados persistentes. Os bytes de objetos não representam o tamanho
físico total do backend SeaweedFS, que também conserva o histórico do MVP.
O orçamento inicial E00 de 76,80 GiB era uma hipótese, não um pico observado.

Meça uma nova fase sem sobrescrever as evidências registradas:

```bash
bash scripts/project.sh scripts/measure_resources.py \
  --output artifacts/reproduction-expansion/silver_resources.json \
  --workdir .runtime/tmp/expansion-stages -- \
  .venv/bin/python -m scripts.run_expansion silver --bronze-id "$BRONZE_ID"
```

[Recursos E01](../evidencias/E01_PERFIL_EXECUCAO.md),
[Silver E03](../evidencias/E03_SILVER_EXPANSAO.md),
[publicação E07](../evidencias/E07_PUBLICACAO_EXPANSAO.md) e
[métricas F09 históricas](../historico/mvp/operacao/METRICAS.md).
