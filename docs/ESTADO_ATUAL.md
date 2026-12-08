# Estado atual verificado — Credit Risk Lakehouse

Revisão em 07/12/2026. Base de verificação: catálogo e contratos versionados,
manifestos locais aprovados e evidências E00–E08. Os números abaixo descrevem a
entrega real registrada, sem afirmar nova execução pesada ou serviço ativo agora.

## População e produtos

| Medida | Valor |
|---|---:|
| Tabelas lógicas de treino | 17 |
| Arquivos Parquet RAW | 32 |
| Arquivos adquiridos com dicionário | 33 |
| Casos da base RAW completa | 1.526.659 |
| Casos selecionados, janeiro–setembro/2020 | 447.305 |
| Desenvolvimento, janeiro–maio/2020 | 259.695 |
| Avaliação temporal, junho–setembro/2020 | 187.610 |
| Linhas Bronze / Silver, soma entre tabelas | 92.174.107 |
| Conversões de datas Silver | 58 |
| Blocos de atributos Gold | 16 |
| Atributos retrospectivos | 166 |
| Colunas de features / ABT lógica com target | 170 / 171 |
| Tabelas analíticas / meses | 5 / 9 |
| Tabelas Delta por publicação S3 | 42 |
| Testes aprovados na execução E08 | 174, zero ignorados |

Seleção: `[2020-01-01, 2020-10-01)` por `date_decision`, sem limite de casos.
Desenvolvimento e avaliação são disjuntos por `case_id` e juntos formam a janela.
Todas as observações auxiliares desses casos são mantidas, inclusive históricos
fora das datas de decisão. Linhas somadas entre tabelas não são pessoas únicas.

## Fontes e volume

| Tabela lógica | Linhas Bronze/Silver na janela |
|---|---:|
| `train_applprev_1` | 2.316.343 |
| `train_applprev_2` | 5.084.023 |
| `train_base` | 447.305 |
| `train_credit_bureau_a_1` | 5.016.039 |
| `train_credit_bureau_a_2` | 74.277.008 |
| `train_credit_bureau_b_1` | 36.557 |
| `train_credit_bureau_b_2` | 544.870 |
| `train_debitcard_1` | 49.716 |
| `train_deposit_1` | 45.828 |
| `train_other_1` | 50.077 |
| `train_person_1` | 784.268 |
| `train_person_2` | 418.411 |
| `train_static_0` | 447.305 |
| `train_static_cb_0` | 446.999 |
| `train_tax_registry_a_1` | 1.145.923 |
| `train_tax_registry_b_1` | 1.063.435 |
| `train_tax_registry_c_1` | 0 |

`train_tax_registry_c_1` integra o contrato e a publicação com schema preservado,
mesmo sem linhas na janela. Coberturas e contagens RAW completas estão em
[E00](evidencias/E00_PERFIL_FONTES.md) e [E02](evidencias/E02_BRONZE_TEMPORAL.md).

A publicação reúne 17 Silver + 16 blocos Gold + quatro tabelas de produtos
(features/labels para cada ABT) + cinco analíticas = 42 Delta.
O leitor padrão entrega 41, omitindo labels de avaliação e target da Silver base.
Essa guarda de API não é uma ACL contra acesso direto pelo proprietário local.

## Identidades da execução de referência

| Artefato | Identificador registrado |
|---|---|
| Bronze temporal | `a728cbc74ed5507307b398a5` |
| Silver original | `ef9c66b2a9d86511bcb8d3d5` |
| Gold original | `363ce1dd9aec8f446a69eb1b` |
| Análise original | `407b64011bf6d040484813e8` |
| Publicação S3 original, CURRENT ao final de E07/E08 | `58c3de42fe5b3c61ad3eeede` |
| Publicação simulada retida no histórico | `269bbb84aca22e4e44d9289b` |

Esses IDs permitem conferir as evidências locais. Uma reprodução deve usar os
IDs produzidos pelos próprios comandos. Não são defaults universais.

## Interfaces e contratos vigentes

- Aquisição: `scripts.acquire_expansion`; catálogo `home_credit_expansion_catalog.yaml`.
- Bronze: `scripts.build_expansion_bronze`; política `temporal_policy_v1.yaml`.
- Silver/auditoria/Gold/análise/revisão: `scripts.run_expansion`; contratos `expansion_*`.
- Entrega S3: `scripts/run_expansion_delivery.sh` e `scripts.deliver_expansion`.
- Perfil Spark: `spark_expansion.yaml`, `local[2]`, driver de 8 GiB em JVM nova.
- Namespace S3: `lakehouse-expansion-v1`, independente de `lakehouse-v1`.

[Reprodução completa](../README.md#reproduzir-a-entrega-atual),
[contratos](contratos/README.md) e [operação](operacao/COMANDO_UNICO.md).

## Limites e referências históricas

Uso retrospectivo: `ml_ready=false`, `eligible_predictors=[]`, sem modelo treinado.
Disponibilidade histórica, maturação do target e identidade global de pessoa
não estão comprovadas. A análise da reserva foi descritiva e não é avaliação
preditiva independente. A fonte não fornece CDC; revisões são simuladas.

Os 174 testes são o resultado histórico E08 no ambiente existente; a instalação
limpa F10 aprovou 153 testes do escopo anterior. CI remota não está comprovada.
Novas verificações documentais não reescrevem essas evidências nem seus hashes.

O [histórico F00–F11](historico/mvp/README.md) mantém os manuais de três fontes,
recorte por hash de até 50 mil casos, 23 datas, ABT de 19 colunas e 22 meses.
Os módulos, YAMLs e testes dessa trilha continuam válidos para regressão; seus
limites não se aplicam à entrega atual. O [mapa de auditoria](REVISAO_CONSISTENCIA.md)
explica os arquivos preservados e as verificações desta revisão.
