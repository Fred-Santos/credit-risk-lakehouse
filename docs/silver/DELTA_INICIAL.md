# Materialização Delta atual

[build_silver](../../src/expansion/silver.py) cria 17 tabelas Delta em
`data/silver/expansion/<silver_id>/tables/<nome_lógico>/`, preservando os nomes
`train_*`. A E03 aprovou 92.174.107 linhas, inclusive a tabela vazia com schema.

## Identidade e publicação local

A identidade inclui manifesto Bronze, seleção, contrato, versão Spark e hashes
de implementação. A escrita ocorre em staging privado sob lock local cooperante,
com `errorifexists`. Cada Delta é relida, validada e comparada com a transformação
esperada. O manifesto `_silver.json` registra UUID, versão, schema, linhas,
checksums, população e provas de preservação por tabela.

O snapshot original começa na versão zero de cada Delta. O pacote só aparece
por rename depois da aprovação conjunta. Isso não oferece transação global
entre tabelas. A ativação de consumo S3 é outra etapa, documentada em
[publicação](../PUBLICACAO_E_RECUPERACAO.md).

## Reexecução e leitura

Se o ID já existir, `verify_package` confere identidade/status e checksums,
sem sobrescrever ou acrescentar commits. Alteração de bytes é erro explícito.
`open_silver` valida a cadeia de pais e abre os pins com `versionAsOf`, conferindo
UUID e schema. Ler os diretórios como Parquet ignoraria o log transacional.

```bash
bash scripts/project.sh -m scripts.run_expansion silver --bronze-id "$BRONZE_ID"
```

[Execução completa](EXECUCAO_INICIAL.md), [contrato](../contratos/SILVER_INICIAL.md)
e [materializador histórico de três tabelas](../historico/mvp/silver/DELTA_INICIAL.md).
