# Matriz operacional da entrega atual

A matriz E07 é implementada por
[delivery.py](../../src/expansion/delivery.py) e
[deliver_expansion.py](../../scripts/deliver_expansion.py).
Ela recebe snapshots original/corrigido aprovados, publica o conjunto de 42
Delta e mantém os prefixos e ponteiros do MVP preservados.

| Cenário | Aceitação registrada |
|---|---|
| Preflight | 33 arquivos RAW, Bronze e cadeia Silver/Gold/análise verificados |
| Cópia privada interrompida | CURRENT anterior preservado |
| Falha antes do ponteiro | Manifesto aprovado pode existir, ponteiro permanece anterior |
| Falha após o ponteiro | Novo CURRENT reconhecido e retry do mesmo ID |
| Retry | Reuso da publicação aprovada, sem sobrescrever seus bytes |
| Propagação de revisão auxiliar | Um caso de features de desenvolvimento muda; labels/avaliação preservadas |
| Histórico e rollback | Ambos os manifestos legíveis e retorno ao original aprovado |
| Reinício real do serviço | Persistência e CURRENT conservados |
| Consumidor em outra JVM | API S3/S3A, sem dados locais, indicadores reconciliados |
| Fechamento | CURRENT nos dados originais; revisão simulada retida separadamente |

Reprodução: [publicação e recuperação](../PUBLICACAO_E_RECUPERACAO.md).
Resultados e limites: [E07](../evidencias/E07_PUBLICACAO_EXPANSAO.md).
Aceitação automatizada: [X01–X17](../testes/MATRIZ_EXPANSAO.md).
A E08 registrou 174 testes aprovados, zero ignorados, no ambiente existente.
A [matriz F09 histórica](../historico/mvp/operacao/MATRIZ_OPERACIONAL.md) continua
como regressão própria, sem transferir seus estados/alertas para a expansão.
