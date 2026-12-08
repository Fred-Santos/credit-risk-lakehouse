# Ambiente local da entrega atual

A execução usa Linux x86_64/WSL2, Bash, runtimes isolados e Spark em modo local.
As 17 fontes e 447.305 casos foram executados com `local[2]` e driver de 8 GiB.
O [procedimento completo](../README.md#reproduzir-a-entrega-atual) é a referência
para reproduzir os dados e a publicação.

## Preparar

```bash
bash scripts/bootstrap_environment.sh
bash scripts/bootstrap_analysis.sh
bash scripts/bootstrap_objects.sh
```

| Componente | Versão fixada e função |
|---|---|
| Python | 3.11.14, `.venv/` |
| Java Temurin JRE | 17.0.21+9, `.runtime/java/` |
| PySpark / Delta | 3.5.7 / 3.3.2 |
| PyYAML / Kaggle CLI | 6.0.3 / 2.2.5 |
| Gráficos | Lock separado `requirements.analysis.lock` |
| SeaweedFS | 4.53, binário e cliente em `.runtime/` |
| Cliente S3 | Lock separado `requirements.objects.lock` |
| Hadoop S3A / AWS SDK Java | 3.3.4 / 1.12.262 |

Não é necessário Docker nem instalação Spark externa. Os bootstraps fixam
versões e hashes. Os wrappers `project.sh`, `analysis.sh` e `objects.sh`
selecionam os runtimes; respeitam `JAVA_HOME` existente. Em outra cópia, use
seu Java portátil, sem apontar ao runtime da instalação anterior.

## Perfil e capacidade

[spark_expansion.yaml](../configs/spark_expansion.yaml) define heap de 8 GiB,
`local[2]`, quatro partições de shuffle e UTC. Os entrypoints atuais selecionam
esse perfil explicitamente e conferem o heap efetivo. O perfil padrão
`spark.yaml` de 2 GiB permanece para regressão histórica e fixtures.
Uma JVM existente não pode ter seu heap redimensionado; use processo novo.

O host observado tinha cerca de 15,46 GiB visíveis ao Linux/WSL. A Silver
registrou pico RSS amostrado da árvore de 9,59 GiB, incluindo memória fora do heap
e possível contagem repetida de páginas compartilhadas. Não é requisito mínimo
garantido. Reserve disco para RAW, camadas, temporários e histórico publicado;
o envelope E00 era hipótese de orçamento, não medição de pico.
[Métricas atuais](operacao/METRICAS.md) e [E07](evidencias/E07_PUBLICACAO_EXPANSAO.md).

## Autenticação e aquisição

Com acesso próprio à competição, configure o token no prompt oculto do terminal:

```bash
bash scripts/project.sh scripts/configure_kaggle_token.py
bash scripts/project.sh -m scripts.acquire_expansion
```

O token fica em `.kaggle/access_token`, com acesso restrito, fora do Git.
O wrapper também admite o formato legado `kaggle.json` e um
`KAGGLE_CONFIG_DIR` já configurado. O fluxo atual verifica/adquire **33 arquivos**:
32 Parquets de treino e dicionário. O comando padrão
`src.pipelines.download_home_credit` baixa somente o conjunto inicial de seis
arquivos e, sozinho, não prepara a entrega atual.
A RAW é completa; a seleção temporal ocorre depois na Bronze.
[Fonte e condições registradas](governance/SOURCE.md).

## Serviço e encerramento

```bash
bash scripts/objects.sh -m src.object_store.service start
bash scripts/objects.sh -m src.object_store.service status
bash scripts/objects.sh -m src.object_store.service stop
```

O SeaweedFS usa loopback e persiste em `data/object-store/seaweedfs/`.
Parar preserva dados, credenciais e publicações. Não apague runtime, RAW ou
backend para encerrar uma sessão. A entrega E07 deixa o serviço disponível para
consumo; isso não afirma seu estado atual sem uma consulta.
[Operação S3](objetos/OPERACAO.md).

A prova de instalação nova F10 e suas 153 verificações pertencem ao
[ambiente histórico](historico/mvp/AMBIENTE_LOCAL.md). E08 registrou 174 testes
sem ignorados no ambiente existente, com os e2e do MVP e da expansão.
[Execução e CI](testes/EXECUCAO_E_CI.md).
