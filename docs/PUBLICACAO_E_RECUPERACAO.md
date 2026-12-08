# Publicação, recuperação e retenção atuais

Implementação: [expansion/publication.py](../src/expansion/publication.py).
Namespace: `lakehouse-expansion-v1`, bucket local `credit-risk-local`.
O serviço compartilhado é [SeaweedFS](objetos/OPERACAO.md).

## Conjunto aprovado

Cada publicação fixa **42 tabelas Delta**: 17 Silver + 16 blocos Gold + quatro
tabelas de features/labels das duas ABTs + cinco analíticas. Manifestos Bronze,
Silver, Gold, análise, contratos, auditoria temporal e relatórios ficam
referenciados por hash. A RAW permanece local, rastreável pelo manifesto Bronze.

Os arquivos Delta são copiados por streaming e SHA-256, preservando logs, UUIDs
e versões. Logs com caminhos externos/absolutos são recusados. O readback S3A
confere UUID, versão, schema e contagem de cada tabela antes do aceite conjunto.
A igualdade de bytes transfere a prova local dos valores para a cópia S3.

## Ativação e falhas

Intenções e manifestos são imutáveis. CURRENT é trocado por PUT condicional,
com ETag como precondição. SHA-256 verifica conteúdo. Lock local limita escritores
cooperantes a um host/driver; não se declara coordenação distribuída.

| Momento da falha | Comportamento verificado em E07 |
|---|---|
| Após cópia privada | CURRENT permanece na publicação anterior |
| Antes da troca do ponteiro | Manifesto pode existir, CURRENT continua anterior |
| Depois da troca | CURRENT pode já indicar o novo conjunto; consultar e retomar |
| Retry de publicação aprovada | Mesmo ID, verificação e reuso sem sobrescrever |
| Rollback | Seleciona manifesto anterior aprovado, sem regravar dados |
| Reinício do servidor | Dados e ponteiro preservados; consumo por outra JVM aprovado |

A matriz restaura CURRENT aos dados originais. A correção simulada permanece em
histórico separado. As propriedades Delta originais são preservadas; não se
afirma que defaults foram reescritos. O contrato operacional prevê mínimo de
30 dias, pins indefinidos e proíbe VACUUM real. Não há limpeza destrutiva automática.

## Executar e consumir

Após Bronze, Silver, auditoria, Gold e análise, crie a Silver simulada com
`revision-demo` e use seu ID como `CORRECTED_SILVER_ID`:

```bash
bash scripts/run_expansion_delivery.sh \
  "$SILVER_ID" "$GOLD_ID" "$ANALYSIS_ID" "$CORRECTED_SILVER_ID"
bash scripts/objects.sh -m scripts.deliver_expansion consume --selection-id "$BRONZE_ID"
```

O shell gera auditoria/Gold/análise corrigidas e exercita entrega e recuperação.
O preflight verifica RAW e snapshots aprovados; não recompõe RAW→Gold do zero.
Recibos: `artifacts/expansion/e07_runs/`, tentativas em `publication_attempts/`.
Leitura histórica usa `consume --selection-id ID --publication-id ID_APROVADO`.
O leitor padrão retorna 41 das 42 tabelas: esconde labels individuais de avaliação
e remove target da Silver base. É guarda de API, não ACL do proprietário local.

[Comandos completos](../README.md#4-publicar-no-s3-local-e-verificar-a-recuperação),
[evidência E07](evidencias/E07_PUBLICACAO_EXPANSAO.md) e
[protocolo F05 histórico](historico/mvp/PUBLICACAO_E_RECUPERACAO.md).
