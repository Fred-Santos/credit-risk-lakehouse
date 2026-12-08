# Lineage e inventário da entrega atual

O [estado consolidado](../ESTADO_ATUAL.md) lista as 17 fontes e contagens.
Os manifestos são a trilha executável de origem e dependências; não se usa o
inventário RAW/Bronze de fevereiro como estado vigente.

| Identificador/artefato | O que fixa |
|---|---|
| Catálogo RAW e `_acquisition` | Competição, arquivo remoto, tamanho e SHA-256 |
| `selection_id` / `_bronze.json` | Política, arquivos RAW, implementação, população e saídas Bronze |
| `silver_id` / `_silver.json` | Bronze ou pai, contrato e pins de todas as Silver |
| Auditoria temporal | Hash do manifesto Silver e limitações de disponibilidade |
| `gold_id` / `_gold.json` | Silver, auditoria, contratos, blocos, produtos e provas |
| `analysis_id` / `_analysis.json` | Silver/Gold, política, tabelas e relatórios |
| `publication_id` / manifesto S3 | 42 Delta, arquivos/logs, UUIDs, versões e referências por hash |
| `run_id` | Uma tentativa; não é identidade da publicação ou população |

A cadeia de revisões Silver verifica hashes dos pais e recusa ciclos. Tabelas
inalteradas podem continuar apontando para o pai, preservado. A Gold registra
pins de dependência e a publicação exige concordância da cadeia Silver/Gold/análise.

O [catálogo de campos](../../configs/contracts/expansion_feature_sources_v1.yaml)
e o [contrato Gold](../../configs/contracts/expansion_gold_v1.yaml) fornecem
origem, agregação, unidade e regra de nulos por atributo. Não são um catálogo
externo automatizado ou prova de identidade global de cliente.

Dados individuais ficam locais. As evidências versionadas trazem contagens,
hashes e resultados. Paths em `data/` e `artifacts/` referem-se à instalação da
execução registrada e não são arquivos distribuídos com um clone.
[Lineage F09 histórico](../historico/mvp/operacao/LINEAGE_E_INVENTARIO.md).
