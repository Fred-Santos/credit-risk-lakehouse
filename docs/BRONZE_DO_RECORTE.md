# Bronze temporal — entrada, publicação e recuperação

Entrypoint: [build_expansion_bronze.py](../scripts/build_expansion_bronze.py).
Implementação: [expansion.py](../src/bronze/expansion.py).
Entrada: 32 Parquets e dicionário do [catálogo](../configs/home_credit_expansion_catalog.yaml).
Política: [seleção temporal](RECORTE_E_LOTES.md).

## Executar

```bash
bash scripts/project.sh -m scripts.acquire_expansion
bash scripts/project.sh -m scripts.build_expansion_bronze
```

O comando usa `spark_expansion.yaml`, `local[2]` e heap de 8 GiB em JVM nova.
Retorna JSON com `selection_id`, `status`, população, contagens por tabela,
configuração e reuso. A sequência que encadeia os IDs está no
[README](../README.md#1-adquirir-as-fontes-e-construir-a-bronze).

## Verificação e preservação

Antes de ler, confere competição, caminho, tamanho e SHA-256 de cada RAW contra
o journal `_acquisition`. Os shards de cada tabela exigem schemas idênticos.
A base exige chave única/não nula e data ISO válida. As auxiliares são filtradas
pelos casos da base, sem conversão de negócio ou limite próprio de linhas.

Metadados acrescentados: `_source_file`, `_selection_id`, `_run_id` e
`_ingested_at_utc`. O arquivo de origem precisa pertencer aos shards catalogados.
Data de ingestão não comprova disponibilidade histórica para predição.

## Publicação e retry

As 17 tabelas são escritas em staging privado sob lock local cooperante. Cada
saída é relida e comparada com a RAW selecionada por multiconjunto nos dois
sentidos. Os checksums RAW são conferidos novamente ao terminar.
Só após todas as verificações o pacote recebe `_bronze.json` aprovado e rename
para `data/bronze/expansion/<selection_id>/`. Não há gate `_READY` neste fluxo.

Uma falha preserva `_progress.json` no staging, sem promover o pacote parcial.
Retry com destino já existente verifica identidade, checksums, conjunto de
fontes e reconciliação. Bytes divergentes bloqueiam a execução; não apague a
saída para forçar reuso. As publicações aprovadas permanecem preservadas.

## Resultado e limites

A E02 registrou 447.305 casos e 92.174.107 linhas nas 17 tabelas. A Bronze não é
Delta; a conversão ocorre na Silver. A estrutura vazia de `train_tax_registry_c_1`
é preservada. [Qualidade](QUALIDADE_BRONZE.md), [reconciliação](RECONCILIACAO_BRONZE.md)
e [evidência E02](evidencias/E02_BRONZE_TEMPORAL.md).
O builder antigo por arquivo e gate `_READY` está no [histórico](historico/mvp/BRONZE_DO_RECORTE.md).
