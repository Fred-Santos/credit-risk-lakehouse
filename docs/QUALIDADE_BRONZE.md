# Qualidade da Bronze temporal

O aceite atual é implementado em [src/bronze/expansion.py](../src/bronze/expansion.py),
no comando [build_expansion_bronze](../scripts/build_expansion_bronze.py).
A Bronze mantém tipos e valores RAW das 17 tabelas; não imputa, deduplica ou
converte datas auxiliares. O contrato completo de negócio é aplicado na
[Silver](contratos/EXPANSAO_SILVER_E_ABT.md#silver).

| Verificação Bronze | Efeito da falha |
|---|---|
| Journal, competição, tamanhos e SHA-256 RAW | Bloqueia antes da seleção |
| Schemas idênticos entre shards e sem colisão de metadados | Bloqueia leitura lógica |
| `case_id` base único/não nulo e `date_decision` ISO válida | Bloqueia definição da coorte |
| Seleção de todas as auxiliares pelos mesmos IDs | Preserva relacionados da coorte |
| Valores e multiplicidade após gravação | Bloqueia promoção se `exceptAll` divergir |
| `_source_file` pertencente ao catálogo | Bloqueia proveniência desconhecida |
| RAW estável ao fim e checksums das saídas | Bloqueia entrada mutável ou reuso alterado |

Esses checks não comprovam sozinhos domínios, chaves auxiliares, finitude ou
vínculos de grupos. As verificações adicionais estão no contrato Silver
`expansion_silver_v1.yaml`, com rejeição do snapshot inteiro.
Uma tabela vazia pode ser legítima: `train_tax_registry_c_1` tem zero registros
na janela, mas continua exigida no conjunto de tabelas.

A E02 registrou zero diferenças nas 17 tabelas, total de 92.174.107 linhas e
447.305 casos. [Evidência](evidencias/E02_BRONZE_TEMPORAL.md) e
[como executar](BRONZE_DO_RECORTE.md).
`quality_rules_bronze.yaml` e os 39 checks F02 pertencem ao
[fluxo histórico](historico/mvp/QUALIDADE_BRONZE.md); não são a lista de checks desta Bronze.
