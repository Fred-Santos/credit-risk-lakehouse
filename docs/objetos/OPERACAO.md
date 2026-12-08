# Operação S3 local da entrega atual

O serviço SeaweedFS é compartilhado pelo projeto. A entrega atual publica
42 tabelas Delta em `lakehouse-expansion-v1`, com manifestos e CURRENT próprios.
O [protocolo atual](../PUBLICACAO_E_RECUPERACAO.md) e a
[evidência E07](../evidencias/E07_PUBLICACAO_EXPANSAO.md) descrevem publicação,
recuperação, rollback, reinício e consumidor independente.

## Preparar e iniciar

Na raiz, com o ambiente principal Python/Java já preparado:

```bash
bash scripts/bootstrap_objects.sh
bash scripts/objects.sh -m src.object_store.service start
bash scripts/objects.sh -m src.object_store.service status
```

O bootstrap verifica o SHA-256 oficial do tar SeaweedFS 4.53, extrai somente o
binário regular esperado e instala o cliente S3 pelas versões/hashes de
`requirements.objects.lock`. Tudo fica em `.runtime`; não é instalado um daemon
do sistema. Na primeira sessão S3A, Ivy resolve os JARs Hadoop/AWS fixados.

O serviço cria credenciais aleatórias em `.runtime/object-store/credentials.json`,
com modo 0600. A configuração de autenticação também é privada, fora do Git.
Não copiar chaves para YAMLs ou comandos. O bucket é `credit-risk-local`, região
técnica `us-east-1`, endpoint **http://127.0.0.1:18333**. Esse nome de região não
representa conexão à AWS.

| Componente | HTTP local | gRPC local |
|---|---|---|
| S3 | 18333 | 28333 |
| Filer | 18888 | 28888 |
| Master | 19333 | 29333 |
| Volume | 19340 | 29340 |
| Controle interno | 18535 | 28535 |

Todos os listeners são em 127.0.0.1. WebDAV, catálogos Iceberg/Lance, UI
administrativa e porta administrativa legada foram desabilitados; o modo mini
conserva as portas internas de controle declaradas acima. Telemetria externa
foi desativada. Não há acesso de rede de outros computadores configurado.

O volume é limitado a 32 segmentos de até 128 MiB, sem pré-alocação configurada.
O laboratório mantém metadados e arquivos persistentes em
`data/object-store/seaweedfs/`, ignorado pelo Git. Esse diretório pertence ao
servidor; a aplicação lê/grava dados pela API S3 e pelo conector S3A.


## Publicar e consumir

A sequência de construção dos snapshots e captura dos IDs está no
[README](../../README.md#reproduzir-a-entrega-atual). Com os IDs da sua execução:

```bash
bash scripts/run_expansion_delivery.sh \
  "$SILVER_ID" "$GOLD_ID" "$ANALYSIS_ID" "$CORRECTED_SILVER_ID"
bash scripts/objects.sh -m scripts.deliver_expansion consume --selection-id "$BRONZE_ID"
```

O shell gera as derivações corrigidas e testa as duas publicações; termina com
CURRENT nos dados originais. O consumidor inicia o serviço e o mantém ativo.
Para leitura histórica, acrescente `--publication-id ID_APROVADO` sem trocar CURRENT.
Não use o admin `--sample` do MVP para consultar o namespace atual.

```text
s3a://credit-risk-local/lakehouse-expansion-v1/
  published/<selection_id>/<publication_id>/silver/<tabela>/
  published/<selection_id>/<publication_id>/gold/<tabela>/
  publications/<selection_id>/manifests/<publication_id>.json
  publications/<selection_id>/blobs/<sha256>
  publications/<selection_id>/intents/
  publications/<selection_id>/activations/
  publications/<selection_id>/_CURRENT.json
```

São 17 Silver, 16 blocos, quatro produtos features/labels e cinco analíticas.
O leitor padrão valida o conjunto e retorna 41 tabelas, omitindo labels de
avaliação e removendo target da Silver base. A guarda não é uma ACL local.

## Parar, reiniciar e manter

```bash
bash scripts/objects.sh -m src.object_store.service stop
bash scripts/objects.sh -m src.object_store.service restart
```

O controlador verifica PID/binário/diretório e conserva o backend persistente.
Parar é suficiente para encerrar. A E07 verificou reinício e consumo em outra JVM.
Não há rotina destrutiva de retenção: mínimo operacional de 30 dias, pins
indefinidos, sem VACUUM real. As propriedades Delta originais foram preservadas.
Remover diretórios do backend destruiria histórico e não faz parte do procedimento.

Testes usam prefixos/serviços temporários próprios e removem apenas suas fixtures.
A validação é de um host/driver com escritores cooperantes, sem concorrência
distribuída, alta disponibilidade ou garantia de equivalência com AWS.
A demonstração F08 e seu layout de cinco tabelas estão no
[manual histórico](../historico/mvp/objetos/OPERACAO.md).
