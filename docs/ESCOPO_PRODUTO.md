# Produto de dados — Credit Risk Lakehouse

Revisão documental: 07/12/2026. Estado executado: E00–E08, com base nos contratos,
manifestos locais e evidências. O [estado consolidado](ESTADO_ATUAL.md) distingue
fontes completas, população selecionada e produtos publicados.

## Problema e público

Entregar bases analíticas de crédito rastreáveis para uma equipe simulada de
análise de risco. O consumidor precisa explicar o grão, conferir os indicadores
e reproduzir uma publicação anterior após correções ou falhas. O responsável
pelo laboratório é Frederico Costa; não há operação empresarial de produção.

A fonte mantida é Home Credit — Credit Risk Model Stability. São integradas
as 17 tabelas lógicas de treino, em 32 Parquets completos, mais o dicionário.
A RAW tem 1.526.659 casos na base. A seleção por `date_decision` conserva todos
os 447.305 casos em `[2020-01-01, 2020-10-01)`, sem amostragem, e todas as
observações auxiliares relacionadas. Bronze e Silver somam 92.174.107 linhas
entre tabelas; esse total não representa casos ou pessoas únicos.

## Produtos e grãos

| Produto | Grão e dimensão executada |
|---|---|
| Bronze temporal | 17 tabelas Parquet, grãos originais e proveniência |
| Silver | 17 tabelas Delta, chaves por nível e 58 datas convertidas sem perda |
| Blocos Gold | 16 blocos, um por auxiliar, agregados por caso |
| ABT de desenvolvimento | 259.695 casos de janeiro–maio/2020 |
| ABT de avaliação temporal | 187.610 casos de junho–setembro/2020 |
| Features de cada ABT | Uma linha por caso; 166 atributos e quatro metadados |
| Labels de cada ABT | `case_id/target`, em Delta separada |
| Análise | Cinco tabelas, relatório e gráficos sobre nove meses |
| Publicação | 42 tabelas Delta por manifesto aprovado no S3 local |

A ABT lógica une features e label e tem 171 colunas. Históricos são agregados
antes dos joins; `case_id` é caso de crédito, sem identidade global de pessoa
comprovada. `train_tax_registry_c_1` tem zero linhas na janela, com schema mantido.

## Perguntas e aceitação

| Pergunta | Evidência da entrega atual |
|---|---|
| Como variam volume e desfecho por mês? | `monthly`, nove meses, numerador e denominador explícitos |
| Quais auxiliares cobrem os casos? | `coverage`, 16 fontes por mês |
| Quais atributos estão ausentes e como se compõe o público? | `missingness` e `composition` |
| Como diferem os dois períodos? | `period_compare`, uso descritivo explícito dos rótulos |
| Uma revisão auxiliar chega à Gold? | E03/E07: correção simulada, um caso alterado, labels preservadas |
| É possível recuperar e reproduzir uma publicação? | E07: falhas, retry, histórico, rollback, reinício e outra JVM |

Método: [perguntas e denominadores](analise/PERGUNTAS_E_METODO.md).
Resultados: [análise de público](analise/PUBLICO_EXPANSAO.md).
Normas: [contratos](contratos/README.md). Aceitação: [X01–X17](testes/MATRIZ_EXPANSAO.md)
e regressão histórica [T01–T24](testes/MATRIZ_ACEITACAO.md).

## Limites da entrega

Os produtos são retrospectivos. `ml_ready=false` e `eligible_predictors=[]`:
disponibilidade histórica de atributos, maturação do target e independência por
pessoa entre períodos não estão comprovadas. Nenhum modelo foi treinado.
O acesso aos rótulos da avaliação na análise foi exclusivamente descritivo;
essa análise não equivale a uma avaliação preditiva independente.

A fonte é estática, sem CDC. Revisões, reenvios e falhas são simulações declaradas.
A execução usa Linux/WSL, Spark `local[2]`, driver de 8 GiB e SeaweedFS local,
um host/driver com escritores cooperantes. Delta garante transação por tabela;
manifestos e CURRENT coordenam o conjunto na aplicação. Não há cluster,
SLA, streaming, agendador ou infraestrutura AWS provisionada.

Dados individuais, derivados, credenciais e outputs permanecem locais.
As condições registradas da fonte estão em [SOURCE](governance/SOURCE.md).
A instalação limpa F10 foi comprovada para o MVP; E08 registrou a suíte ampliada
com 174 testes aprovados e zero ignorados no ambiente local existente.
Essas execuções não são apresentadas como um novo ensaio em ambiente limpo.

## Evolução concluída

O recorte por hash de até 50 mil casos e três fontes pertence ao
[MVP histórico](historico/mvp/README.md). A entrega atual usa seleção temporal
sem teto de casos; as 17 fontes e as duas ABTs já foram executadas.
Qualquer nova janela, fonte ou uso preditivo exige contratos e validação próprios.
