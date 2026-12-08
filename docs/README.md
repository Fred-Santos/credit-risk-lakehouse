# Documentação do Credit Risk Lakehouse

O projeto entrega um pipeline local de crédito com PySpark, Delta Lake e S3
compatível via SeaweedFS. A entrega atual integra 17 fontes lógicas de treino,
447.305 casos e 92.174.107 linhas relacionadas, com duas ABTs e 42 Delta no S3. Os produtos são retrospectivos e não estão aprovados
para treino preditivo. Dados reais, credenciais e saídas individuais ficam locais.

## Caminho principal

| Documento | O que permite avaliar |
|---|---|
| [Estado atual verificado](ESTADO_ATUAL.md) | Volumes, políticas, IDs e interfaces conferidos |
| [Arquitetura](entrega/ARQUITETURA.md) | Componentes, fluxo e garantias |
| [Escopo do produto](ESCOPO_PRODUTO.md) | Problema, entregas e limites |
| [Decisões técnicas](DECISOES.md) | Escolhas, justificativas e alternativas |
| [README principal](../README.md#reproduzir-a-entrega-atual) e [reprodução](entrega/REPRODUCAO.md) | Execução atual com dados reais e alternativas sintéticas |
| [Demonstração sintética](entrega/DEMONSTRACAO.md) | Fluxo verificável sem credenciais Kaggle |
| [Resultados da expansão](analise/PUBLICO_EXPANSAO.md) | População, indicadores e limites de interpretação |
| [Fonte e condições de uso](governance/SOURCE.md) | Acesso e restrições dos dados |

## Contratos, operação e testes

- [Contratos atuais](contratos/README.md) e [detalhamento Silver/ABTs](contratos/EXPANSAO_SILVER_E_ABT.md).
- [Publicação e recuperação atuais](evidencias/E07_PUBLICACAO_EXPANSAO.md) e [operação S3 local](objetos/OPERACAO.md).
- Procedimentos atuais: [publicação e recuperação](PUBLICACAO_E_RECUPERACAO.md), [operação por fases](operacao/COMANDO_UNICO.md) e [lineage e inventário](operacao/LINEAGE_E_INVENTARIO.md).
- [Histórico do MVP](historico/mvp/README.md): manuais F00–F11, configurações e interfaces preservados para regressão.
- [Execução dos testes e CI](testes/EXECUCAO_E_CI.md).
- [Matriz T01–T24 do MVP](testes/MATRIZ_ACEITACAO.md) e [matriz X01–X17 da expansão](testes/MATRIZ_EXPANSAO.md).

## Evidências do MVP

Os identificadores F preservam a referência às execuções históricas. Os números
abaixo descrevem o MVP e não substituem os resultados posteriores da expansão.

| Evidência | Resultado documentado |
|---|---|
| [F02 — Bronze](evidencias/F02_RECONCILIACAO_BRONZE.md) | Igualdade dos valores e rastreabilidade |
| [F03 — Silver](evidencias/F03_EXECUCAO_SILVER.md) | Persistência Delta e contratos |
| [F04 — Incremental](evidencias/F04_INCREMENTAL.md) | Correções, reenvios, atrasos e reconstrução |
| [F05 — Publicação](evidencias/F05_PUBLICACAO.md) | Versões aprovadas, retry e histórico |
| [F06 — Gold](evidencias/F06_GOLD.md) | ABT e indicadores reconciliados |
| [F07 — Análise](evidencias/F07_ANALISE.md) | Resultados e reprodução analítica |
| [F08 — Objetos](evidencias/F08_OBJETOS.md) | Delta/S3A, recuperação e persistência |
| [F09 — Operação](evidencias/F09_MATRIZ_OPERACIONAL.md) | Cenários operacionais de sucesso e falha |
| [F10 — Aceitação](evidencias/F10_ACEITACAO.md) | 153 testes obrigatórios em ambiente novo |
| [F11 — Entrega](evidencias/F11_ENTREGA.md) | Demonstração, reprodução e pacote sintético |

## Expansão

As evidências E registram a execução com 17 fontes e 447.305 casos selecionados
por data de decisão. A sequência de comandos atual está no
[README principal](../README.md#reproduzir-a-entrega-atual); os documentos de
evidência detalham cada execução e seus limites.

| Evidência | Conteúdo |
|---|---|
| [E00 — Inventário](evidencias/E00_INVENTARIO_EXPANSAO.md) | Fontes e escopo |
| [E01 — Perfil de execução](evidencias/E01_PERFIL_EXECUCAO.md) | Configuração e capacidade medidas |
| [E02 — Aquisição](evidencias/E02_AQUISICAO_EXPANSAO.md) e [Bronze](evidencias/E02_BRONZE_TEMPORAL.md) | Origem e seleção temporal |
| [E03 — Silver](evidencias/E03_SILVER_EXPANSAO.md) | 17 tabelas Delta validadas |
| [E04 — Atributos e tempo](evidencias/E04_ATRIBUTOS_E_TEMPO.md) | Auditoria temporal e pendências para ML |
| [E05 — ABTs](evidencias/E05_ABTS_TEMPORAIS.md) | 166 atributos e separação de features e labels |
| [E06 — Público](evidencias/E06_PUBLICO_EXPANSAO.md) | Análise retrospectiva de nove meses |
| [E07 — Publicação](evidencias/E07_PUBLICACAO_EXPANSAO.md) | 42 Delta no S3 local e recuperação |
| [E08 — Aceitação](evidencias/E08_ACEITACAO_EXPANSAO.md) | 174 testes aprovados, zero ignorados, no ambiente local existente |

A CI está configurada; as evidências registram execução local, sem job remoto
comprovado. A aprovação point in time para ML continua pendente.

## Atualização e consistência

A [revisão de consistência](REVISAO_CONSISTENCIA.md) identifica os artefatos antigos
preservados, os manuais substituídos e como verificar links e contratos.
Materiais pessoais de estudo são locais e ignorados pelo Git; o caminho principal
acima é suficiente para avaliar e reproduzir o repositório versionado.
