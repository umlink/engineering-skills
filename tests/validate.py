"""Check the skill package and the two public installation guides."""
from pathlib import Path
import re
import shlex
import sys
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]


def check_links(doc, text, root=ROOT):
    for link in re.findall(r'\]\(([^)]+)\)', text):
        url = urlsplit(link)
        if url.scheme or not url.path:
            continue
        target = (doc.parent / unquote(url.path)).resolve()
        if root not in target.parents or not target.is_file():
            raise ValueError(f'{doc}: broken local link {link}')


def read_skill(doc):
    text = doc.read_text(encoding='utf-8')
    parts = re.split(r'^---[ \t]*$', text, maxsplit=2, flags=re.M)
    if len(parts) != 3 or parts[0]:
        raise ValueError(f'{doc}: missing frontmatter')
    data = yaml.safe_load(parts[1])
    if not isinstance(data, dict):
        raise ValueError(f'{doc}: expected a YAML mapping')
    name = data.get('name')
    if not isinstance(name, str) or len(name) > 64 or not re.fullmatch(r'eng(?:-[a-z0-9]+)+', name):
        raise ValueError(f'{doc}: invalid skill name')
    description = data.get('description')
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError(f'{doc}: missing or invalid description')
    manual = name == 'eng-correct'
    if data.get('disable-model-invocation') is not manual:
        raise ValueError(f'{doc}: wrong Claude Code invocation policy')
    config = doc.parent / 'agents' / 'openai.yaml'
    settings = yaml.safe_load(config.read_text(encoding='utf-8'))
    policy = settings.get('policy') if isinstance(settings, dict) else None
    automatic = not manual
    if not isinstance(policy, dict) or policy.get('allow_implicit_invocation') is not automatic:
        raise ValueError(f'{config}: wrong Codex invocation policy')
    body = re.sub(r'<!--.*?-->', '', parts[2], flags=re.S)
    if not any(line.strip() and not line.lstrip().startswith('#') for line in body.splitlines()):
        raise ValueError(f'{doc}: missing instructions')
    # A skill must still resolve its references when it is the only installed package.
    check_links(doc, text, doc.parent)
    return name


def check_guide(doc, names):
    text = doc.read_text(encoding='utf-8')
    check_links(doc, text)
    links = re.findall(r'\[(eng-[\w-]+)\]\(skills/([\w-]+)/SKILL.md\)', text)
    if sorted(links) != [(n, n) for n in names]:
        raise ValueError(f'{doc}: skill table must link each skill exactly once')
    commands = re.findall(r'^npx .*? skills@\S+ remove (.+)$', text, flags=re.M)
    if len(commands) != 1 or sorted(shlex.split(commands[0].split(' -a ')[0])) != names:
        raise ValueError(f'{doc}: removal command does not match skills/')


def main():
    skills = {}
    for folder in sorted((ROOT / 'skills').iterdir()):
        if not folder.is_dir():
            continue
        name = read_skill(folder / 'SKILL.md')
        for reference in folder.rglob('*.md'):
            if reference.name != 'SKILL.md':
                check_links(reference, reference.read_text(encoding='utf-8'), folder)
        if name in skills:
            raise ValueError(f'{folder}: duplicate name {name}')
        skills[name] = folder
    if not skills:
        raise ValueError('No skills found')
    for name, folder in skills.items():
        if folder.name != name:
            raise ValueError(f'{folder}: expected directory name {name}')
    for guide in ('README.md', 'README.en.md'):
        check_guide(ROOT / guide, sorted(skills))
    print(f'PASS {len(skills)} skills, self-contained links, guides and removal commands')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, yaml.YAMLError) as error:
        sys.exit(str(error))
