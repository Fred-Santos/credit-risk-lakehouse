# Consultar o estado operacional atual

Não existe painel/supervisor agregado da expansão equivalente ao status F09.
A consulta atual combina recibos, manifestos verificados e o consumidor S3.
O [estado documentado](../ESTADO_ATUAL.md) refere-se à execução E00–E08, não a
uma consulta em tempo real ao serviço.

```bash
bash scripts/objects.sh -m src.object_store.service status
bash scripts/objects.sh -m scripts.deliver_expansion consume --selection-id "$BRONZE_ID"
```

O consumidor lê CURRENT do namespace `lakehouse-expansion-v1`, valida as 42 Delta
e retorna 41 por padrão, omitindo labels de avaliação e target na Silver base.
O resultado e a reconciliação mensal ficam em
`artifacts/expansion/e07_independent_consumer.json` e no diretório do run.
O comando inicia o serviço caso necessário e o mantém ativo após consumo.

`status=passed` em um recibo não significa que essa publicação é CURRENT.
A publicação vigente deve ser consultada pelo registro S3 da seleção. O último
estado registrado em E07/E08 aponta para os dados originais; a revisão simulada
está no histórico. Não se afirma que o serviço está ativo sem consulta efetiva.

Os scripts não implementam os alertas/cache F09 para a expansão. Recursos são
medidos por fase, e limites estão em [métricas](METRICAS.md).
[Estados e retomada](ESTADOS_E_ERROS.md), [publicação](../PUBLICACAO_E_RECUPERACAO.md)
e [resumo F09 histórico](../historico/mvp/operacao/RESUMO_OPERACIONAL.md).
