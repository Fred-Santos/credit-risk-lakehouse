# Operar a entrega atual

A entrega de 17 fontes é executada por fases explícitas, encadeando os IDs.
O [README](../../README.md#reproduzir-a-entrega-atual) contém a sequência copiável
com captura dos IDs em JSON. Execute na raiz, em Bash, com código zero entre fases.

| Etapa | Interface |
|---|---|
| Adquirir 33 arquivos | `scripts.acquire_expansion` |
| Selecionar casos e construir Bronze | `scripts.build_expansion_bronze` |
| Silver | `scripts.run_expansion silver --bronze-id ID` |
| Auditoria temporal | `scripts.run_expansion audit --silver-id ID` |
| Duas ABTs | `scripts.run_expansion gold --silver-id ID` |
| Análise | `scripts.run_expansion analysis --silver-id ID --gold-id ID` |
| Correção simulada | `scripts.run_expansion revision-demo --silver-id ID` |
| Entrega/recuperação | `bash scripts/run_expansion_delivery.sh SILVER GOLD ANALISE SILVER_CORRIGIDA` |
| Consumidor S3 | `scripts.deliver_expansion consume --selection-id ID` |

Use `scripts/project.sh` nas fases Spark, `scripts/analysis.sh` na análise e
`scripts/objects.sh` no consumidor S3. Todos compartilham o runtime principal;
as extensões gráficas e S3 têm locks separados. A expansão usa perfil de 8 GiB,
JVM nova e namespaces próprios. Não copie IDs das evidências para uma instalação nova.

Não há supervisor único da expansão com todos os estados/códigos F09. O shell
de entrega começa nos snapshots aprovados e gera as derivações da correção;
não realiza aquisição e Bronze. [Estados e retomada](ESTADOS_E_ERROS.md).
Os comandos `src.pipelines.run_lakehouse` e `operate_lakehouse` continuam
restritos ao [MVP histórico](../historico/mvp/operacao/COMANDO_UNICO.md).
