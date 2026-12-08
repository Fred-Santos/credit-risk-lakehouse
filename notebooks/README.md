# Notebooks e execução atual

Use [analise_expansao.ipynb](analise_expansao.ipynb) para inspecionar a entrega
atual de 17 fontes e os agregados dos 447.305 casos. O notebook recebe IDs
explícitos dos pacotes aprovados, verifica manifestos/checksums e lê agregados;
não depende de caminhos Windows ou estado de kernel antigo. Ele é distribuído
sem outputs. A execução das camadas continua nos [scripts](../README.md#reproduzir-a-entrega-atual).

`analise_silver.ipynb` é a exploração histórica Bronze→Silver, com 236 células,
164 com outputs na versão original e caminho Windows do ambiente inicial.
Não é entrypoint atual nem contrato executável dos tratamentos. Seu SHA-256 é
referenciado por `silver_policy_v1.yaml` e pelo inventário F03; o arquivo é
preservado para manter as evidências. A classificação `outside_mvp` do inventário
não significa que fontes ainda estejam fora da entrega atual.

O export de código remove outputs/attachments e recalcula hashes somente na
cópia de validação. As políticas de divulgação de dados continuam em
[SOURCE](../docs/governance/SOURCE.md). O [estado atual](../docs/ESTADO_ATUAL.md)
e os contratos `expansion_*` são a referência de volume e regras.
