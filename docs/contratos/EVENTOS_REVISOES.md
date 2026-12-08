# Contrato atual de revisões simuladas

Implementação: [revisions.py](../../src/expansion/revisions.py).
O esquema de cada tabela vem de
[expansion_silver_v1.yaml](../../configs/contracts/expansion_silver_v1.yaml).
O protocolo aceita qualquer uma das 17 fontes, com grão definido por tabela.

## Conteúdo e precedência

A execução fixa o pai Silver e o manifesto de eventos, com arquivos Parquet
tipados e checksums. Os upserts carregam a linha inteira e revisão positiva; a simulação
precisa ser declarada. Não há CDC fornecido pela competição. Chaves, schema,
domínios e relações são validados antes de aprovar o snapshot derivado.

A maior revisão vence. Repetições iguais são idempotentes; payloads divergentes
na mesma chave/revisão dentro do lote ou contra a revisão vigente bloqueiam a
escrita. Eventos ultrapassados não modificam o estado. A v1 não implementa
deletes nem novos casos fora da coorte. Novas linhas auxiliares de casos
existentes são permitidas, sujeitas ao contrato.

## Persistência e dependências

O pai é imutável e permanece pinado por hash. Apenas tabelas alteradas recebem
cópia privada e MERGE. As inalteradas mantêm pins do pai. Uma reconstrução por
anti-join/union confere o estado resultante. O manifesto registra casos afetados
e meses antigos/novos; alteração de `date_decision` recalcula as janelas.
Índices da fonte não são identidade estável garantida entre extrações externas.

## Demonstração

```bash
bash scripts/project.sh -m scripts.run_expansion revision-demo --silver-id "$SILVER_ID"
```

O ID retornado é o novo snapshot Silver. Audite-o antes de gerar Gold/análise
corrigidas. O [procedimento E07](../PUBLICACAO_E_RECUPERACAO.md) valida propagação,
retry e histórico e restaura CURRENT para os dados originais.
O replay em três lotes, os hashes canônicos JSONL e o contrato
`home_credit_events_v1.yaml` pertencem ao [MVP preservado](../historico/mvp/contratos/EVENTOS_REVISOES.md).
