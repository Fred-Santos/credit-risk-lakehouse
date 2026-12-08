# Seleção temporal e revisões simuladas

## População atual

A política executável é [temporal_policy_v1.yaml](../configs/temporal_policy_v1.yaml).
A seleção usa `date_decision` da `train_base`, com início inclusivo e fim exclusivo:

| População | Intervalo | Casos executados |
|---|---|---:|
| Desenvolvimento | `[2020-01-01, 2020-06-01)` | 259.695 |
| Avaliação temporal | `[2020-06-01, 2020-10-01)` | 187.610 |
| Público | `[2020-01-01, 2020-10-01)` | 447.305 |

As duas primeiras janelas são contíguas, disjuntas por `case_id` e formam a
população pública. A base RAW completa tem 1.526.659 casos; 1.079.354 ficam
fora da janela. Não há limite de casos, seed ou ordenação por hash neste fluxo.
As janelas são de decisão; não são datas de ingestão ou garantia point in time.

Cada uma das 16 auxiliares conserva todas as linhas dos casos selecionados por
semi-join, inclusive históricos com datas fora da janela. A soma das 17 tabelas
é 92.174.107 linhas. A fonte `train_tax_registry_c_1` permanece vazia com schema.
Selecionar um limite independente de linhas auxiliares quebraria os históricos.

## Identidade e preservação

[build_temporal_bronze](../src/bronze/expansion.py) fixa catálogo, política,
checksums RAW, implementação e versão Spark na identidade. O ID tem 24 caracteres
hexadecimais. A saída é imutável em `data/bronze/expansion/<selection_id>/`.
Um novo conjunto de entradas/políticas pode produzir novo ID. Retry confere os
bytes e a reconciliação antes de reutilizar; não sobrescreve saída divergente.

Execute a [aquisição e Bronze](../README.md#1-adquirir-as-fontes-e-construir-a-bronze)
e use o `selection_id` retornado. Os IDs das evidências são históricos, não defaults.

## Revisões atuais

O snapshot temporal não se divide em lotes por `WEEK_NUM`. As revisões usam
[full-row upserts tipados](contratos/EVENTOS_REVISOES.md) em snapshots derivados
imutáveis. Podem mudar auxiliares de casos existentes; a v1 não implementa
deletes ou entrada de novos casos fora da coorte. O experimento de correção é
simulado e não representa CDC da competição.

A seleção por hash e os três lotes por semana estão preservados somente no
[procedimento histórico](historico/mvp/RECORTE_E_LOTES.md).
