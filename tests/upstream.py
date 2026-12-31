"""Reconstruct the seven packages from a pinned local checkout of cursor/plugins."""
import argparse
import json
from pathlib import Path
import subprocess

import yaml

ROOT = Path(__file__).resolve().parents[1]
REV = '6806285baa693aa11896f68bdb1b9d12d54ff779'
URL = f'https://github.com/cursor/plugins/blob/{REV}/pstack/'


def extract(checkout):
    files = {}
    index = ['# pstack', '', f'[cursor/plugins @ {REV}]({URL}README.md) · [MIT]({URL}LICENSE)']
    license_text = (checkout / 'pstack/LICENSE').read_text(encoding='utf-8')

    def section(path, first, last, *, until=None):
        if '/' not in path:
            path = f'skills/{path}/SKILL.md'
        lines = (checkout / 'pstack' / path).read_text(encoding='utf-8').splitlines()
        text = '\n'.join(lines[first - 1:last])
        if first == 3 and last == 3 and text.startswith('description:'):
            text = yaml.safe_load(text)['description']
        if until:
            text = text[:text.index(until)].rstrip()
        anchor = f'L{first}-L{last}'
        if path.endswith('/bug-fix.md') and first == 10:
            text = text.removeprefix('4. ')
        if path == 'skills/principle-explain-the-number/SKILL.md':
            text = text.replace('../benchmark-checklist/SKILL.md', 'references/benchmark-checklist.md')
        return text, f'[{path} {anchor}]({URL}{path}#{anchor})'

    def package(name, description, *blocks):
        index.extend(['', f'## [{name}](skills/{name}/SKILL.md)', ''])
        description = description if isinstance(description, list) else [description]
        index.append('- `description` ← ' + ' + '.join(link for _, link in description))
        description = ' '.join(text for text, _ in description)
        line = 6
        for text, link in blocks:
            start = line + 1
            line = start + text.count('\n') + 1
            index.append(f'- [L{start}–{line-1}](skills/{name}/SKILL.md#L{start}-L{line-1}) ← {link}')
        blocks = [text for text, _ in blocks]
        base = Path('skills') / name
        manual = name == 'eng-correct'
        header = f'---\nname: {name}\ndescription: {json.dumps(description)}\ndisable-model-invocation: {str(manual).lower()}\n---'
        files[base / 'SKILL.md'] = '\n\n'.join([header, *blocks]) + '\n'
        files[base / 'LICENSE'] = license_text
        files[base / 'agents/openai.yaml'] = f'policy:\n  allow_implicit_invocation: {str(not manual).lower()}\n'

    prompt = 'skills/poteto-help/references/prompting.md'
    prototype = 'skills/poteto-mode/playbooks/prototype.md'
    package('eng-requirements',
            [section('in-your-own-words', 7, 7), section('sharpen', 3, 3, until=' Use for /')],
            section('in-your-own-words', 7, 7),
            section('sharpen', 7, 16))

    package('eng-criteria',
            section(prompt, 3, 3),
            section(prompt, 1, 17),
            section('figure-it-out', 15, 23))

    package('eng-decide',
            section('principle-exhaust-the-design-space', 3, 3),
            section('principle-exhaust-the-design-space', 7, 7),
            section('principle-exhaust-the-design-space', 3, 3),
            section('principle-exhaust-the-design-space', 9, 9),
            section(prototype, 1, 14))

    package('eng-build',
            section('principle-foundational-thinking', 3, 3),
            section('poteto-mode', 35, 42),
            section('principle-model-the-domain', 7, 15),
            section('principle-boundary-discipline', 7, 11),
            section('principle-type-system-discipline', 7, 13),
            section('principle-make-operations-idempotent', 7, 15),
            section('principle-migrate-callers-then-delete-legacy-apis', 7, 7),
            section('principle-migrate-callers-then-delete-legacy-apis', 3, 3),
            section('principle-migrate-callers-then-delete-legacy-apis', 9, 14),
            section('principle-separate-before-serializing-shared-state', 7, 11),
            section('principle-sequence-verifiable-units', 7, 13))

    package('eng-review',
            section('interrogate', 9, 9),
            section('interrogate', 7, 13),
            section('in-your-own-words', 7, 7),
            section('interrogate', 19, 19),
            section('interrogate', 21, 23))

    package('eng-verify',
            section('principle-prove-it-works', 3, 3),
            section('principle-prove-it-works', 7, 11),
            section('figure-it-out', 42, 42),
            section('skills/poteto-mode/playbooks/bug-fix.md', 1, 1),
            section('skills/poteto-mode/playbooks/bug-fix.md', 10, 10),
            section('principle-test-behavior-not-implementation', 7, 14),
            section('principle-explain-the-number', 7, 14))
    reference = Path('skills/eng-verify/references/benchmark-checklist.md')
    text, link = section('benchmark-checklist', 7, 34)
    files[reference] = text + '\n'
    index.append(f'- [benchmark-checklist]({reference}) ← {link}')

    package('eng-correct',
            section('correct', 3, 3, until=' Use for /'),
            section('correct', 7, 32))

    files[Path('SOURCES.md')] = '\n'.join(index) + '\n'
    return files


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    git = ['git', '-C', str(args.checkout)]
    if subprocess.check_output(git + ['rev-parse', 'HEAD'], text=True).strip() != REV:
        parser.error(f'expected cursor/plugins at {REV}')
    if subprocess.check_output(git + ['status', '--porcelain', '--', 'pstack']):
        parser.error('expected a clean pstack checkout')
    expected = extract(args.checkout)
    if args.write:
        for path, contents in expected.items():
            (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / path).write_text(contents, encoding='utf-8')
    paths = {p.relative_to(ROOT) for p in (ROOT / 'skills').rglob('*') if p.is_file()}
    paths.add(Path('SOURCES.md'))
    errors = paths ^ expected.keys()
    errors.update(p for p in paths & expected.keys() if (ROOT / p).read_bytes() != expected[p].encode())
    if errors:
        parser.error('upstream mismatch: ' + ', '.join(map(str, sorted(errors))))
    print(f'PASS {len(paths)} files match pstack @ {REV}')
