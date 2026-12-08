# Estados, erros e retomada da entrega atual

As fases atuais usam recibos e manifestos, sem herdar a máquina de estados ou
os códigos especializados do supervisor F09. Código de saída zero é necessário
para encadear a próxima fase; uma exceção produz saída não zero.

| Artefato | Significado |
|---|---|
| Staging e `_progress.json` | Trabalho privado em execução ou diagnóstico de falha |
| `_bronze.json`, `_silver.json`, `_gold.json`, `_analysis.json` com `passed` | Pacote local aprovado com hashes e provas |
| `artifacts/expansion/runs/<run>/receipt.json` | Fase, ID, reuso e heap de uma execução concluída |
| `publication_attempts/<run>.json` | Resultado da tentativa de publicar, inclusive falha |
| Manifesto S3 aprovado | Conjunto pinado disponível para leitura histórica |
| `_CURRENT.json` | Publicação escolhida para consumo atual, não último processo executado |

Uma falha local não promove pacote parcial. Um pacote aprovado existente é
verificado antes do reuso; corrupção não é corrigida por sobrescrita automática.
Preserve staging/logs e investigue a causa, especialmente identidade, hash,
schema, chaves ou parentesco de snapshots. Use IDs explícitos no retry.

Uma falha S3 antes do ponteiro preserva CURRENT anterior. Depois da troca, a
publicação nova pode estar ativa mesmo com tentativa marcada como falha.
Consulte o ponteiro/recibos e retome o mesmo conjunto. A matriz E07 verifica esse
caso, rollback e reinício. Não deduza publicação vigente pela pasta mais nova.
[Publicação e recuperação](../PUBLICACAO_E_RECUPERACAO.md).

A auditoria temporal pode terminar com `status=passed` enquanto `ml_ready=false`:
o procedimento passou e a elegibilidade preditiva continua bloqueada.
As diferenças intencionais de uma correção são avaliadas pelo cenário de
propagação, não por exigir igualdade com o baseline.
[Estados F09 históricos](../historico/mvp/operacao/ESTADOS_E_ERROS.md).
