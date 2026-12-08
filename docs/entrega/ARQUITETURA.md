# Arquitetura da entrega local

O produto entrega duas ABTs por caso de crédito e cinco tabelas analíticas retrospectivas.
O laboratório demonstra ingestão verificável, incremento por revisão e consumo
de conjuntos aprovados. Não oferece decisão de crédito, previsão ou serviço de produção.

## Expansão vigente — E00–E08

A expansão usa todas as 17 tabelas de treino, seleciona todos os casos de
janeiro–setembro/2020 e preserva os históricos relacionados. As publicações têm
escopo próprio e não substituem silenciosamente os manifests do MVP.

```mermaid
flowchart LR
    R[RAW: 32 Parquets e dicionário] --> B[Bronze temporal: 447.305 casos]
    B --> S[17 Silver Delta: grãos e chaves explícitos]
    S --> F[16 blocos: 166 atributos retrospectivos]
    F --> D[ABT desenvolvimento: 259.695 casos]
    F --> T[ABT avaliação: 187.610 casos]
    D --> A[Features e labels separadas]
    T --> A
    A --> P[Análise pública: 5 tabelas e gráficos]
    S --> M[Manifesto S3: 42 tabelas pinadas]
    A --> M
    P --> M
    M --> C[CURRENT por CAS após aprovação]
    C --> L[Consumidor S3 independente]
```

| Responsabilidade | Implementação da expansão |
|---|---|
| Catálogo e recorte | `configs/home_credit_expansion_catalog.yaml`, `temporal_policy_v1.yaml`, `src/bronze/expansion.py` |
| Contratos e qualidade | `configs/contracts/expansion_silver_v1.yaml`, `src/expansion/quality.py`, `silver.py` |
| Revisões | `src/expansion/revisions.py`: pai imutável, MERGE privado, casos/períodos afetados |
| Atributos | `src/expansion/features.py`: índice zero, agregação hierárquica ponderada, SQL independente |
| Tempo e Gold | `temporal.py`, `gold.py`: auditoria de disponibilidade, ABTs disjuntas e labels separadas |
| Análise | `analysis.py`: nove meses, denominadores, cobertura, ausências e comparações descritivas |
| Publicação | `publication.py`: bytes Delta idênticos, UUID/versão/schema/contagem e closure |
| Recuperação | `delivery.py`: falhas privadas e após ativação, retry, leitura histórica e rollback |

As tabelas físicas publicadas são 17 Silver, 16 blocos Gold, quatro tabelas de
features/labels e cinco analíticas. O prefixo é `lakehouse-expansion-v1`;
CURRENT terminou nos dados originais na execução E07/E08. A correção simulada fica no histórico e os
dois ponteiros do MVP tiveram os mesmos hashes antes e depois da entrega.

A aprovação é da aplicação, não uma transação Delta entre tabelas. A cópia S3
mantém os arquivos/logs originais e verifica SHA-256; não executa casts novos ou
recalcula silenciosamente features durante a publicação. Retenção: snapshots
pinados, sem VACUUM real. Leitura e escrita foram validadas em um host e driver
cooperante, sem garantia de disponibilidade ou concorrência distribuída.

A Gold é retrospectiva. O contrato mantém `ml_ready=false` e lista vazia de
preditores aprovados point in time. Data do evento e data de aquisição não
comprovam disponibilidade histórica. Maturação do target e identidade global
de cliente entre períodos continuam não demonstradas. O leitor padrão não
retorna labels individuais da avaliação; isso é uma guarda de API, não uma ACL.

Ver [contratos](../contratos/EXPANSAO_SILVER_E_ABT.md),
[análise](../analise/PUBLICO_EXPANSAO.md) e
[publicação executada](../evidencias/E07_PUBLICACAO_EXPANSAO.md).

## Histórico preservado

O desenho de três fontes, ABT de 19 colunas, cinco Delta por publicação e
supervisor F09 está no [arquivo do MVP](../historico/mvp/README.md).
Seus módulos continuam testados, sem limitar os produtos atuais descritos acima.
