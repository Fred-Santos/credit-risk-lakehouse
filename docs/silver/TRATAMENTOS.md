# Tratamentos Silver atuais e controle de perdas

Norma: [expansion_silver_v1.yaml](../../configs/contracts/expansion_silver_v1.yaml).
Execução: `transform` e `build_silver` em
[src/expansion/silver.py](../../src/expansion/silver.py).

As 17 tabelas preservam todos os campos Bronze. São convertidas somente as
58 datas enumeradas no contrato, incluindo `date_decision`. Cada valor não nulo
exige ISO `yyyy-MM-dd`, parse válido e roundtrip idêntico. Qualquer perda bloqueia
o pacote inteiro, sem descarte silencioso. Outros tipos, negativos, códigos,
sentinelas e nulos permanecem como vieram da origem.

O snapshot inicial acrescenta `_source_revision=1` (bigint) e
`_is_simulated=false` (boolean). Datas posteriores à decisão são preservadas
e auditadas separadamente; uma data futura pode ser programada/transformada,
e não prova sozinha vazamento ou disponibilidade histórica.

Antes da escrita, [quality.py](../../src/expansion/quality.py) valida schema,
chaves não nulas/não negativas/únicas, domínios, finitude e referência à base.
A estática principal exige cobertura integral. Vínculos entre grupos de níveis
históricos são auditados sem assumir identidade financeira entre índices.

Depois da escrita Delta, faz-se full outer join por chaves previamente auditadas
e comparação null-safe de todas as células, incluindo proveniência. Não há
tolerância numérica nesta transformação sem agregações. A E03 registrou zero
novos nulos nas datas e preservação das 92.174.107 linhas.

Para investigar uma entrada rejeitada sem aprová-la automaticamente:

```bash
bash scripts/project.sh -m scripts.diagnose_expansion_source \
  --bronze-id "$BRONZE_ID" --table train_applprev_1
```

O diagnóstico grava artefatos privados por chave, arquivo e regra. A Bronze
original permanece preservada. [Contrato integrado](../contratos/EXPANSAO_SILVER_E_ABT.md)
e [tratamentos históricos de 23 datas](../historico/mvp/silver/TRATAMENTOS.md).
