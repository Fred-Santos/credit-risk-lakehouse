# Configurações atuais e contratos históricos

A entrega atual usa `home_credit_expansion_catalog.yaml`, `temporal_policy_v1.yaml`,
`spark_expansion.yaml`, `expansion_features_v1.yaml`, `expansion_analysis_v1.yaml`
e os contratos `contracts/expansion_*`. Os entrypoints `scripts.*expansion`
selecionam essas configurações explicitamente. [Mapa de contratos](../docs/contratos/README.md).

`paths.yaml` e `object_store_v1.yaml` são compartilhados. O cliente da expansão
substitui em memória o prefixo padrão por `lakehouse-expansion-v1`; não altera o
YAML do serviço nem os ponteiros `lakehouse-v1` do MVP.

As demais políticas de amostra, Silver inicial, incremental, publicação, Gold e
operação preservam o fluxo histórico e seus hashes. `spark.yaml` de 2 GiB é o
perfil padrão para essa trilha/fixtures, não o perfil da execução atual de dados
reais. `sample_policy.yaml` limita somente o recorte histórico por hash.

Não se deve trocar números ou hashes nesses contratos para aparentar ampliação:
a expansão tem contratos completos próprios e as duas trilhas são testadas.
[Estado verificado](../docs/ESTADO_ATUAL.md) e [histórico](../docs/historico/mvp/README.md).
