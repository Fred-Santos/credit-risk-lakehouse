# Histórico do MVP — F00 a F11

Estes manuais preservam a implementação original com três fontes e seleção por
hash de até 50 mil casos. São referência para regressão e interpretação das
[evidências F](../../README.md#evidências-do-mvp), não instruções da entrega atual.

A entrega atual integra 17 fontes com seleção temporal sem teto de casos.
Consulte o [índice atual](../../README.md), o [estado consolidado](../../ESTADO_ATUAL.md)
e o [procedimento de reprodução](../../entrega/REPRODUCAO.md).

## Consulta histórica

- [Ambiente](AMBIENTE_LOCAL.md) e [roteiro F00–F11](ROTEIRO_EXECUCAO_LAKEHOUSE.md).
- [Recorte e lotes](RECORTE_E_LOTES.md), [Bronze](BRONZE_DO_RECORTE.md) e [contratos](contratos/README.md).
- [Silver inicial](silver/EXECUCAO_INICIAL.md) e [incremental](silver/INCREMENTAL.md).
- [Publicação](PUBLICACAO_E_RECUPERACAO.md), [Gold](gold/ABT_E_INDICADORES.md) e [análise](analise/RESULTADOS.md).
- [Operação F09](operacao/COMANDO_UNICO.md) e [S3 F08](objetos/OPERACAO.md).

Os YAMLs, módulos Python e fixtures históricos mantêm os nomes e contratos
originais porque continuam cobertos pelos testes. Não se aplica o limite de
`sample_policy.yaml` aos comandos `scripts.*expansion`.
