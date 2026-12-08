# Revisão de consistência — 07/12/2026

## Critério de verdade

Foram comparados catálogo, políticas temporais, schemas Silver/Gold, implementação
das etapas, manifestos aprovados locais, recibos de publicação/consumo e relatórios
de testes. O [estado consolidado](ESTADO_ATUAL.md) reúne os valores conferidos.
Não foram recomputadas as 92.174.107 linhas nem repetida a suíte integral E08.

A base verificada é: 17 tabelas lógicas, 32 Parquets e dicionário; 447.305 casos
de janeiro–setembro/2020; 259.695 casos de desenvolvimento e 187.610 de avaliação;
166 atributos, 170 colunas de features e 171 na ABT lógica; 42 Delta por
publicação, incluindo a tabela sem registros na janela. Uso ML segue bloqueado.

## Inconsistências corrigidas

| Ponto encontrado | Resultado da revisão |
|---|---|
| Manuais ativos ainda ensinavam seleção por hash, três fontes e lotes por semana | Caminhos principais agora descrevem seleção temporal e os comandos `scripts.*expansion` |
| Silver com 23 datas e nomes `credit_*` aparecia como implementação principal | Manuais atuais usam 17 `train_*`, 58 datas e contrato completo |
| ABT de 19 colunas e análise de 22 meses em arquivos de consulta principal | Contratos e análise descrevem duas ABTs e cinco tabelas sobre nove meses |
| MERGE seletivo da ABT/supervisor F09 pareciam valer para a expansão | Documentado que Gold/análise são reconstruídas e a operação atual é por fases |
| Desenho S3 de cinco tabelas e seis arquivos RAW confundido com a publicação atual | Layout atual explicita 42 Delta, RAW local e cópia de snapshots aprovados |
| Templates RAW com run IDs fictícios, amostragem e alertas não aplicados à expansão | READMEs substituídos por referências aos manifestos e métricas atuais |
| Inventários antigos e `latest_*` pareciam representar o estado atual | Identificados como relatórios históricos, sem alterar os JSONs originais |
| Notebook antigo dependia de Windows/kernel e tinha regras fora do escopo inicial | Novo notebook atual, sem outputs; original preservado por ser fixado por hash |
| README referenciava guia pessoal retirado do Git | Navegação pública passa a depender somente de arquivos distribuídos |
| Progresso no stdout invalidava JSON capturado pelo README | CLIs Bronze/Silver/Gold/análise/revisão enviam progresso Python a stderr e recibo a stdout |
| Aulas locais ainda ensinavam o recorte menor como principal | Guia, referência, plano e capítulos locais atualizados; aulas antigas arquivadas localmente |
| Pacote sintético podia omitir o inventário JSON referenciado pelos manuais | Empacotador inclui JSONs documentais referenciados, mantendo dados/artefatos reais externos ao pacote |

## O que permanece histórico e por quê

Os [manuais F00–F11](historico/mvp/README.md) foram preservados em diretório
próprio com links internos ajustados. Evidências F mantêm contagens, datas e
hashes dos ensaios originais. Evidências iniciais E00/E02 ganharam contexto sobre
as etapas posteriores já concluídas, sem mudar seus resultados.

Os contratos/políticas do MVP, os módulos Python e suas fixtures continuam
ativos para regressão. Alterá-los artificialmente quebraria identidades e provas.
[Mapa de configurações](../configs/README.md). O notebook original e
`INVENTARIO_NOTEBOOK.json` conservam bytes e hashes; estados `outside_mvp` se
referem àquela revisão e não a fontes atualmente pendentes.

Os relatórios JSON de fevereiro/2026, inclusive `latest_*`, são registros
imutáveis do pipeline anterior. O [dicionário RAW](data_dictionary/README_RAW.md)
contém perfis por arquivo daquela inspeção, não contagens da coorte temporal.
Os READMEs de contexto direcionam à documentação e aos contratos atuais.

Os 174 testes da E08 e os 153 da instalação limpa F10 são resultados datados.
A revisão acrescenta dois testes de recibo JSON, elevando o catálogo para 176;
a aprovação dos 105 unitários nesta revisão não é apresentada como uma nova
execução das 176 integrações. Os hashes e JSONs de E08 permanecem preservados.

## Verificação reproduzível

```bash
bash scripts/project.sh scripts/check_documentation.py
bash scripts/project.sh scripts/check_documentation.py --local-evidence
bash scripts/project.sh scripts/check_code.py --report artifacts/documentation/code_checks.json
bash scripts/project.sh scripts/run_tests.py --suite unit --integration-required --report artifacts/documentation/unit_tests.json
```

O primeiro comando não exige dados Home Credit: verifica links/âncoras e dimensões
contra os YAMLs ativos, inclusive hashes entre contratos. O modo local exige os
artefatos de referência e confere os hashes citados nas evidências E e volumes
por tabela no manifesto Bronze. Paths de dados locais são distinguidos de
arquivos que devem acompanhar um clone. O verificador também recusa links
públicos para materiais de estudo ignorados pelo Git.

A evidência local desta revisão fica em `artifacts/documentation/`, separada de
E08. Os checks de código conferem sintaxe Python/shell, YAML, catálogo e matrizes.
Os testes novos verificam parsing do stdout mesmo quando o builder emite
progresso. Não há nova alegação de benchmark, CI remota ou aprovação de ML.

## Resultado da conferência local

A revisão verificou os bytes dos 33 arquivos RAW e os checksums completos dos
pacotes Bronze, Silver, Gold e análise originais. Volumes por tabela e por
população concordaram. O notebook novo executou a leitura/verificação desses
pacotes e dos relatórios agregados sem iniciar Spark ou materializar novas camadas.
Foi mantido sem outputs no repositório.

A cópia documental isolada, sem dados e sem arquivos de estudo pessoais, passou
na verificação. Links inexistentes e uma dimensão antiga injetados apenas nessa
fixture foram rejeitados. O pacote sintético de revisão foi gerado e auditado
localmente; inclui a documentação e o inventário JSON referenciado, sem Home Credit
ou outputs de notebook. Não houve publicação externa desse pacote.

A CI ganhou uma etapa que verifica os manuais do checkout com as dependências
do export sanitizado. O relatório documental faz parte da lista fechada de
artefatos do job; isso configura a verificação e não afirma execução remota.
