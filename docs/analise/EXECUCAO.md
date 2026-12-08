# Executar e reproduzir a análise atual

Prepare os ambientes principal e gráfico, obtenha uma Silver aprovada e sua
Gold correspondente, com os IDs da sua execução. A sequência completa está no
[README](../../README.md#reproduzir-a-entrega-atual).

```bash
bash scripts/analysis.sh -m scripts.run_expansion analysis \
  --silver-id "$SILVER_ID" --gold-id "$GOLD_ID"
```

O comando usa JVM nova com driver de 8 GiB. O recibo JSON informa `id`, `status`,
`reused`, configuração de runtime e heap. O pacote é
`data/gold/expansion-analysis/<id>/`, com `_analysis.json`, cinco tabelas Delta
e `report/` contendo `report.json`, Markdown/HTML, CSVs e figuras PNG/SVG.

O manifesto fixa os hashes Silver/Gold e da política, pins Delta, provas SQL,
contagens e checksums dos relatórios. IDs incompatíveis ou entrada alterada
bloqueiam a construção. Retry valida e reutiliza o mesmo pacote aprovado.
Os dados não são consumidos a partir de outputs de notebook.

Para reproduzir, fixe a mesma cadeia Silver/Gold e política. Os IDs de
`PUBLICO_EXPANSAO.md` identificam a execução registrada; não são valores default
para outra instalação. Uma correção Silver exige Gold e análise derivadas antes
de publicar. A matriz E07 exercita os dois conjuntos e a recuperação.

[Resultados e limites](PUBLICO_EXPANSAO.md), [método](PERGUNTAS_E_METODO.md),
[evidência E06](../evidencias/E06_PUBLICO_EXPANSAO.md) e
[consumo no S3](../PUBLICACAO_E_RECUPERACAO.md).
O relatório de três publicações baseline/corrected/late pertence ao
[procedimento F07 histórico](../historico/mvp/analise/EXECUCAO.md).
