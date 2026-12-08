"""Confere links locais, âncoras e dimensões documentadas contra contratos ativos."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
PERSONAL = {'GUIA_ESTUDO_LAKEHOUSE.md', 'REFERENCIA_ESTUDO_LAKEHOUSE.md',
            'PLANO_PORTFOLIO_LAKEHOUSE.md'}


def public_markdown(root):
    return [root / 'README.md', *sorted(p for folder in ('docs', 'configs', 'notebooks')
        for p in (root / folder).rglob('*.md')
        if 'estudo' not in p.relative_to(root).parts and p.name not in PERSONAL)]


def without_fences(text):
    return re.sub(r'^```[^\n]*\n.*?^```\s*$', '', text, flags=re.M | re.S)


def anchors(text):
    counts = Counter()
    result = set()
    for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*$', without_fences(text), re.M):
        heading = re.sub(r'\[([^]]+)\]\([^)]*\)', r'\1', heading)
        slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        suffix = counts[slug]
        counts[slug] += 1
        result.add(slug + (f'-{suffix}' if suffix else ''))
    return result


def check(root=ROOT, *, local_evidence=False):
    errors = []
    local_links = 0
    files = public_markdown(root)
    texts = {p: p.read_text(encoding='utf-8-sig') for p in files}
    for path, content in texts.items():
        for value in re.findall(r'!?\[[^\]\n]*\]\(([^\s)]+)\)', without_fences(content)):
            if re.match(r'^[a-zA-Z]+:', value):
                continue
            local_links += 1
            relative, _, fragment = unquote(value).partition('#')
            target = (path.parent / relative).resolve() if relative else path
            label = f'{path.relative_to(root)}: {value}'
            if not target.is_relative_to(root.resolve()):
                errors.append('Link fora do repositório: ' + label)
                continue
            parts = target.relative_to(root).parts
            # Evidências locais não acompanham um clone; verificar com --local-evidence.
            if parts and parts[0] in {'data', 'artifacts', '.runtime'}:
                if local_evidence and not target.exists():
                    errors.append('Artefato local ausente: ' + label)
                continue
            if not target.exists():
                errors.append('Destino ausente: ' + label)
            elif target.name in PERSONAL or 'estudo' in parts:
                errors.append('Link público depende de estudo ignorado pelo Git: ' + label)
            elif fragment and target.suffix == '.md':
                target_text = texts.get(target)
                if target_text is None:
                    target_text = target.read_text(encoding='utf-8-sig')
                if fragment not in anchors(target_text):
                    errors.append('Âncora ausente: ' + label)

    def load(relative):
        return yaml.safe_load((root / relative).read_text(encoding='utf-8-sig'))

    catalog = load('configs/home_credit_expansion_catalog.yaml')
    silver = load('configs/contracts/expansion_silver_v1.yaml')
    gold = load('configs/contracts/expansion_gold_v1.yaml')
    features = load('configs/expansion_features_v1.yaml')
    temporal = load('configs/temporal_policy_v1.yaml')
    spark = load('configs/spark_expansion.yaml')['spark']
    sources = set(catalog['tables'])
    if sources != set(silver['tables']) or sources - {'train_base'} != set(features['sources']):
        errors.append('Catálogo, Silver e blocos Gold não cobrem as mesmas fontes')
    if {f['source_table'] for f in gold['features']} != set(features['sources']):
        errors.append('Atributos Gold não cobrem todas as auxiliares')
    for key, relative in [('silver_contract_sha256', 'configs/contracts/expansion_silver_v1.yaml'),
                          ('feature_policy_sha256', 'configs/expansion_features_v1.yaml')]:
        if gold[key] != hashlib.sha256((root / relative).read_bytes()).hexdigest():
            errors.append('Hash contratual divergente: ' + key)
    dimensions = {
        'Tabelas lógicas de treino': len(sources),
        'Arquivos Parquet RAW': sum(len(v) for v in catalog['tables'].values()),
        'Arquivos adquiridos com dicionário': 1 + sum(len(v) for v in catalog['tables'].values()),
        'Conversões de datas Silver': sum(len(v['date_columns']) for v in silver['tables'].values()),
        'Blocos de atributos Gold': len(features['sources']),
        'Atributos retrospectivos': len(gold['features']),
        'Tabelas Delta por publicação S3': len(sources) + len(features['sources']) + 4 + 5,
    }
    state = (root / 'docs/ESTADO_ATUAL.md').read_text()
    for label, expected in dimensions.items():
        if f'| {label} | {expected} |' not in state:
            errors.append(f'Estado consolidado diverge do contrato: {label}={expected}')
    columns = len(gold['metadata']) + len(gold['features'])
    if f'| Colunas de features / ABT lógica com target | {columns} / {columns + 1} |' not in state:
        errors.append('Dimensão do schema das ABTs divergente')
    if gold['ml_ready'] is not False or gold['eligible_predictors']:
        errors.append('Rever documentação: contrato passou a permitir ML')
    if spark['master'] != 'local[2]' or spark['config']['spark.driver.memory'] != '8g':
        errors.append('Perfil de execução mudou; revisar documentação de recursos')
    from src.bronze.expansion import load_temporal_policy
    load_temporal_policy(root / 'configs/temporal_policy_v1.yaml')
    windows = temporal['windows']
    for name, expected in {'development': ('2020-01-01', '2020-06-01'),
                           'evaluation': ('2020-06-01', '2020-10-01'),
                           'public': ('2020-01-01', '2020-10-01')}.items():
        if (windows[name]['start_inclusive'], windows[name]['end_exclusive']) != expected:
            errors.append('Janela mudou; revisar população documentada: ' + name)

    evidence_hashes = 0
    if local_evidence:
        for path in (root / 'docs/evidencias').glob('E*.md'):
            for relative, expected in re.findall(
                    r'`((?:artifacts|data)/[^`]+)`[^\n]*?SHA-256 `([0-9a-f]{64})`', path.read_text()):
                target = root / relative
                evidence_hashes += 1
                if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest() != expected:
                    errors.append(f'Evidência ausente ou hash divergente: {path.name}: {relative}')
        bronze = json.loads((root / 'data/bronze/expansion/a728cbc74ed5507307b398a5/_bronze.json').read_text())
        rows = {n: v['bronze_rows'] for n, v in bronze['tables'].items()}
        for name, count in rows.items():
            formatted = f'{count:,}'.replace(',', '.')
            if f'| `{name}` | {formatted} |' not in state:
                errors.append('Volume documentado diverge do manifesto: ' + name)
        numbers = {'Casos da base RAW completa': bronze['population']['full_base_cases'],
                   'Casos selecionados, janeiro–setembro/2020': bronze['population']['selected_cases'],
                   'Desenvolvimento, janeiro–maio/2020': bronze['population']['windows']['development'],
                   'Avaliação temporal, junho–setembro/2020': bronze['population']['windows']['evaluation'],
                   'Linhas Bronze / Silver, soma entre tabelas': sum(rows.values())}
        for label, count in numbers.items():
            formatted = f'{count:,}'.replace(',', '.')
            if f'| {label} | {formatted} |' not in state:
                errors.append('População documentada diverge do manifesto: ' + label)
    return {'status': 'failed' if errors else 'passed', 'markdown_files': len(files),
            'local_links': local_links, 'contract_dimensions': dimensions,
            'evidence_hashes_verified': evidence_hashes, 'errors': errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local-evidence', action='store_true')
    parser.add_argument('--report', type=Path, default=ROOT / 'artifacts/documentation/review.json')
    args = parser.parse_args()
    result = check(local_evidence=args.local_evidence)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['status'] == 'passed' else 1


if __name__ == '__main__':
    raise SystemExit(main())
