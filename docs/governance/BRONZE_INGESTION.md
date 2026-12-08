# Ingestão Bronze atual

A Bronze atual é um pacote temporal imutável com 17 tabelas lógicas, publicado
após validação conjunta. A RAW permanece íntegra com os 32 Parquets e dicionário.
O builder por arquivo e seus gates individuais pertencem ao
[procedimento histórico](../historico/mvp/governance/BRONZE_INGESTION.md).

A aquisição usa journal por arquivo remoto, tamanho e SHA-256. A seleção conserva
todos os 447.305 casos da janela e todos os relacionados, sem teto de linhas.
O pacote aprovado soma 92.174.107 linhas e carrega proveniência por linha.

Leia [seleção temporal](../RECORTE_E_LOTES.md),
[construção e retry](../BRONZE_DO_RECORTE.md), [qualidade](../QUALIDADE_BRONZE.md)
e [reconciliação](../RECONCILIACAO_BRONZE.md). O manifesto da execução está em
`data/bronze/expansion/<selection_id>/_bronze.json`; a evidência versionada está
em [E02](../evidencias/E02_BRONZE_TEMPORAL.md).
