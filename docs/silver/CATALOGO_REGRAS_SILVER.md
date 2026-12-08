# Catálogo de regras Silver atuais

A entrega atual já materializa e valida 17 tabelas Delta. A norma executável é
[expansion_silver_v1.yaml](../../configs/contracts/expansion_silver_v1.yaml),
com schema completo por tabela e 58 conversões de datas.

| Regra | Decisão aplicada |
|---|---|
| Campos e códigos | Preservar todas as colunas, sem deduplicação, imputação ou sentinelas inferidas |
| Datas enumeradas | ISO estrito, roundtrip e zero perda de valor preenchido |
| Chaves | Grão explícito por nível; nulas, negativas ou duplicadas bloqueiam |
| Relação com base | Zero órfãos; cobertura integral obrigatória para a estática principal |
| Históricos | Manter todas as observações dos casos; agregar somente na Gold |
| Fonte vazia na janela | Preservar tabela e schema, sem linhas inventadas |
| Revisão | `_source_revision` e `_is_simulated`; pai imutável |
| Igualdade | Releitura Delta, auditoria de chaves e comparação exata por célula |
| Rejeição | Bloquear snapshot inteiro, preservar entrada e permitir diagnóstico privado |
| Temporalidade | Preservar datas futuras e auditar, sem aprovação automática para ML |

[expansion_feature_sources_v1.yaml](../../configs/contracts/expansion_feature_sources_v1.yaml)
classifica todos os campos de origem: chave, metadado, rótulo, selecionado
retrospectivo ou preservado apenas na Silver. As 16 auxiliares já contribuem
para os blocos da Gold; não há 14 fontes pendentes de integração.

O notebook `analise_silver.ipynb` e seu inventário `INVENTARIO_NOTEBOOK.json`
são artefatos históricos fixados por hash na política F03. Termos como
`outside_mvp` descrevem aquela revisão e não o catálogo atual. Não são a
especificação dos tratamentos em produção local. Consulte a
[orientação dos notebooks](../../notebooks/README.md) e o
[catálogo histórico](../historico/mvp/silver/CATALOGO_REGRAS_SILVER.md).
