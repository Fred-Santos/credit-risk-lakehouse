# Roteiro atual de execução — Credit Risk Lakehouse

A entrega atual integra 17 fontes e 447.305 casos, com duas ABTs retrospectivas,
análise de nove meses e 42 tabelas Delta publicadas. As fases E00–E08 estão
concluídas no escopo registrado; elegibilidade para ML permanece pendente.

| Etapa | Evidência e instrução |
|---|---|
| Inventário, população e capacidade | [E00/E01 e roteiro consolidado](ROTEIRO_EXPANSAO_HOME_CREDIT.md) |
| Aquisição e Bronze temporal | [Construção](BRONZE_DO_RECORTE.md) e [seleção](RECORTE_E_LOTES.md) |
| Silver completa | [Execução](silver/EXECUCAO_INICIAL.md) e [contrato](contratos/SILVER_INICIAL.md) |
| Auditoria e duas ABTs | [Gold](gold/ABT_E_INDICADORES.md) e [contrato](contratos/ABT.md) |
| Análise retrospectiva | [Método](analise/PERGUNTAS_E_METODO.md) e [resultados](analise/PUBLICO_EXPANSAO.md) |
| Publicação e recuperação | [Procedimento](PUBLICACAO_E_RECUPERACAO.md) e [matriz](operacao/MATRIZ_OPERACIONAL.md) |
| Aceitação | [Testes/CI](testes/EXECUCAO_E_CI.md) e [X01–X17](testes/MATRIZ_EXPANSAO.md) |

A sequência copiável completa está no
[README](../README.md#reproduzir-a-entrega-atual), com IDs produzidos em cada fase.
O [estado atual](ESTADO_ATUAL.md) reúne volumes e interfaces conferidos contra
manifestos e contratos. O [roteiro F00–F11](historico/mvp/ROTEIRO_EXECUCAO_LAKEHOUSE.md)
preserva a primeira implementação de três fontes; não representa trabalho pendente.
