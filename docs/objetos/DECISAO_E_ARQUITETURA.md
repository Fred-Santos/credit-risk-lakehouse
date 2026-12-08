# Armazenamento de objetos — desenho atual

A entrega atual mantém SeaweedFS 4.53 nativo no laboratório Linux/WSL,
com endpoint loopback e dados persistentes locais. A escolha original, alternativas
e fontes consultadas em 13/11/2026 estão no
[registro histórico F08](../historico/mvp/objetos/DECISAO_E_ARQUITETURA.md).
Esta revisão técnica não representa nova pesquisa de versões ou licenças.

O runtime usa Python 3.11.14, Java 17.0.21+9, Spark 3.5.7, Delta 3.3.2,
Hadoop S3A 3.3.4 e AWS SDK Java 1.12.262. O perfil atual é `local[2]`, driver
de 8 GiB em JVM nova. Dependências S3 são isoladas em `requirements.objects.lock`.

## Posição das camadas

| Camada | Filesystem | Publicação S3 atual |
|---|---|---|
| RAW | 32 Parquets completos e dicionário, journal/checksums | Permanece local, com origem referenciada no manifesto Bronze |
| Bronze | 17 tabelas Parquet temporais, 447.305 casos e relacionados | Manifesto referenciado por hash; não é uma cópia de todos os dados Bronze |
| Silver | 17 Delta aprovadas, 92.174.107 linhas somadas | Arquivos/logs copiados e verificados por SHA-256 |
| Gold | 16 blocos e quatro tabelas features/labels | Pins e bytes preservados no conjunto aprovado |
| Análise | Cinco Delta e relatório/gráficos | Tabelas e referências de relatórios no mesmo conjunto |
| Consumo | Manifestos da execução preservados | 42 Delta por publicação; manifesto e CURRENT condicionais |

A expansão usa `lakehouse-expansion-v1`. `lakehouse-v1` e os ponteiros do MVP
permanecem separados. O desenho atual espelha snapshots Delta aprovados por
bytes; não recompõe o replay histórico no S3 durante a publicação E07.

## Garantias e limites

O manifesto fixa UUID, versão, schema, linhas, arquivos e cadeia de dependências.
Cada cópia recebe readback S3A antes da ativação. CURRENT usa PUT condicional
com ETag como precondição; SHA-256 prova integridade. Não se usa rename POSIX
para ativar objetos. Um lock local limita escritores cooperantes do mesmo host;
não se declara coordenação multi-host ou transação Delta multitabular.

A matriz E07 verificou falhas antes/depois da ativação, retry, correção auxiliar,
leitura histórica, rollback e reinício, com consumidor em outra JVM.
Pins permanecem indefinidos e VACUUM real é proibido. O mínimo operacional é
30 dias; as propriedades Delta originais foram preservadas, sem afirmar
reescrita de defaults. Não há AWS provisionada ou garantia de SLA.

[Operação](OPERACAO.md), [protocolo](../PUBLICACAO_E_RECUPERACAO.md) e
[evidência E07](../evidencias/E07_PUBLICACAO_EXPANSAO.md).
