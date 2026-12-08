# Contrato atual — train_static_0

Norma: entrada `train_static_0` de [expansion_silver_v1.yaml](../../configs/contracts/expansion_silver_v1.yaml).
Dois shards RAW formam uma tabela lógica de nível zero. Chave `case_id` única,
não nula e não negativa; exige cobertura completa da base e nenhum caso órfão.
São 1.526.659 linhas RAW e 447.305 linhas na Bronze/Silver da janela atual.

A Silver mantém todos os campos e aplica apenas as conversões ISO enumeradas
no contrato. Não decodifica categorias, imputa ausências ou remove sentinelas
por aparência. Datas posteriores à decisão permanecem disponíveis para análise
retrospectiva; não aprovam uso preditivo.

O bloco Gold seleciona campos diretos segundo
[expansion_features_v1.yaml](../../configs/expansion_features_v1.yaml) e
acrescenta presença/contagem. Não usa a antiga seleção estreita da ABT F06.
[Dicionário e ABT](ABT.md), [contrato integrado](EXPANSAO_SILVER_E_ABT.md)
e [contrato histórico](../historico/mvp/contratos/TRAIN_STATIC_0.md).
