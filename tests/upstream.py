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

    def section(path, first, last, *, until=None, replacements=()):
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
        for old, new in replacements:
            if text.count(old) != 1:
                raise ValueError(f'{path}: expected exactly one occurrence of {old!r}')
            text = text.replace(old, new, 1)
        link = f'[{path} {anchor}]({URL}{path}#{anchor})'
        if replacements:
            link += ' (local wording adaptation)'
        return text, link

    def local(text):
        return text, '**Local adaptation (not upstream text)**'

    def standalone(text):
        return local('## Standalone use (local adaptation)\n\n' + text)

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
            local('Use to clarify or restate a requirement, or deepen an ambiguous or non-trivial request without expanding its scope.'),
            standalone('Restate the goal when requested or clarification is needed. '
                       'Use the sharpening questions only when the request needs deeper framing or the user asks for it. '
                       'A restatement alone does not require rewriting the prompt. '
                       'For an implementation request, continue with the authorized task after clarifying; '
                       'for analysis-only requests, do not implement. Resolve material product or preference choices with the user.'),
            section('in-your-own-words', 7, 7),
            section('sharpen', 7, 16))

    package('eng-criteria',
            local('Use when defining or checking a task goal, scope, measurable acceptance criteria, required evidence, and real constraints before implementation.'),
            standalone('Use the same agreed done checks during implementation and final verification; do not weaken them to pass. '
                       'Capture the pre-change baseline or reproduction when a comparison depends on it. '
                       'Scale the framing to the task, respect explicit approval checkpoints, '
                       'and do not require a separate specification or new artifact for simple work.'),
            section(prompt, 1, 17, replacements=(
                ('The playbook supplies the steps, so a few plain sentences beat a spec.', 'A few plain sentences can be enough; use the workflow appropriate to the task.'),
                ('A list of skills or steps. A hand-written order drops or reorders steps the playbook keeps. Name a skill only to override one choice.', 'A forced list of skills or steps when the agent can choose a suitable workflow.'),
            )),
            section('figure-it-out', 15, 23, replacements=(
                (' (the **prove-it-works** principle skill)', ''),
                ('Reversible work proceeds (the **never-block-on-the-human** principle skill)', 'Authorized reversible work proceeds'),
            )))

    package('eng-decide',
            section('principle-exhaust-the-design-space', 3, 3),
            standalone('Prototype only a material unresolved decision that evidence can settle. '
                       'Reuse a suitable established approach for routine or settled work. '
                       'Keep experiments within the requested scope.'),
            section('principle-exhaust-the-design-space', 7, 7),
            section('principle-exhaust-the-design-space', 9, 9),
            section(prototype, 1, 14, replacements=(
                ('The real build follows Feature.', 'Production implementation is a separate step.'),
                ('Route to Feature.', 'Continue with ordinary implementation if requested.'),
                ('Propose variations the user didn\'t ask for', 'Propose variations within the agreed design decision'),
                ('When comparing alternatives, build them behind one switcher (buttons or a keypress), each variant labeled. This is the **exhaust-the-design-space** principle skill made cheap.',
                 'When comparing visual alternatives, build them behind one switcher (buttons or a keypress), each variant labeled. For non-visual alternatives, comparable command outputs or measurements suffice.'),
                ('via the control skill', 'using the available UI or browser tooling'),
                ('Hand the chosen direction to **Feature** (or `architect` for the shape) for the real build.', 'Use the chosen direction for the real design and build if requested.'),
            )))

    package('eng-build',
            local('Use for implementation, refactoring, architectural design, or bug fixes that require engineering judgment: data structures, boundaries, root causes, retries, or concurrent state.'),
            standalone('Apply only the principles relevant to the task. For small or mechanical changes, use the existing design. '
                       'In retryable operations distinguish repeated attempts from distinct business requests; '
                       'use type-system techniques only where they fit the language. Preserve external compatibility contracts. '
                       'For bugs, reproduce before the fix when feasible and rerun the same check afterward; '
                       'prefer the closest useful check over forced test infrastructure. Commit only when authorized.'),
            section('poteto-mode', 35, 42),
            section('architect', 7, 9, replacements=(
                ('Before writing code, trace every system the change touches, then sketch two different shapes for it',
                 'Before writing code for a non-trivial change, trace the affected systems. For a meaningful unresolved design choice, sketch two different shapes for it'),
            )),
            section('principle-fix-root-causes', 7, 14),
            section('principle-model-the-domain', 7, 15),
            section('principle-boundary-discipline', 7, 11),
            section('principle-type-system-discipline', 7, 13),
            section('principle-make-operations-idempotent', 7, 15, replacements=(
                ('Design every state-changing operation to converge', 'Design retryable state-changing operations to converge'),
                ('Write to a temporary path and rename it into place.', 'For file writes where atomic replacement is appropriate, write to a temporary path and rename it into place.'),
            )),
            section('principle-migrate-callers-then-delete-legacy-apis', 7, 7),
            section('principle-migrate-callers-then-delete-legacy-apis', 3, 3),
            section('principle-migrate-callers-then-delete-legacy-apis', 9, 14),
            section('principle-separate-before-serializing-shared-state', 7, 11),
            section('principle-sequence-verifiable-units', 7, 13))

    package('eng-review',
            local('Use for adversarial review, code or design review, or finding defects and blind spots. Prove findings by running checks; review and report without applying fixes.'),
            standalone('Review directly by default. For high-risk changes, use independent reviewers only when supported and authorized; '
                       'rerun their evidence yourself. State when no independent reviewer ran. '
                       'For a diff review, include in-scope uncommitted changes. Keep the reviewed code unchanged. '
                       'Report unavailable checks as evidence gaps, not verified findings. No verified findings does not mean the change is defect-free.'),
            section('interrogate', 7, 13, replacements=(
                ('State the intent with the **in-your-own-words** skill', 'State the intent in your own words'),
            )),
            section('interrogate', 19, 19, replacements=(
                ('Keep repros in your own worktree.', 'Keep repros in an isolated scratch directory or worktree.'),
            )),
            section('interrogate', 21, 23, replacements=(
                ('Verify each finding per arena Phase F by rerunning its command.', 'Verify each finding by rerunning its command.'),
            )))

    package('eng-verify',
            section('principle-prove-it-works', 3, 3),
            standalone('Check the agreed acceptance criteria and observable effects using the existing tests, CLI, API, or UI first. '
                       'If needed, use the smallest safe repeatable check with the available tools; a new harness is not mandatory. '
                       'Do not change implementation or test expectations for a verification-only request. '
                       'Use platform-equivalent measurement commands when needed. Report unavailable checks and do not treat an evidence gap as a pass.'),
            section('principle-prove-it-works', 7, 11),
            section('figure-it-out', 42, 42),
            section('skills/poteto-mode/playbooks/bug-fix.md', 1, 1),
            section('skills/poteto-mode/playbooks/bug-fix.md', 10, 10),
            section('principle-test-behavior-not-implementation', 7, 14),
            section('tdd', 30, 31),
            section('principle-explain-the-number', 7, 14, replacements=(
                ('run the [benchmark-checklist](references/benchmark-checklist.md) skill',
                 'follow the [benchmark checklist](references/benchmark-checklist.md)'),
            )))
    reference = Path('skills/eng-verify/references/benchmark-checklist.md')
    text, link = section('benchmark-checklist', 7, 34)
    files[reference] = text + '\n'
    index.append(f'- [benchmark-checklist]({reference}) ← {link}')

    package('eng-correct',
            section('correct', 3, 3, until=' Use for /'),
            standalone('Explicit invocation is not permission to modify, commit, push, or trigger remote CI. '
                       'For an analysis-only request, report the evidence and proposed enforcement without writing files. '
                       'Make only authorized changes, run available checks safely, and commit or push only if separately authorized by the task. '
                       'Report missing historical evidence or CI access rather than inventing it.'),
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
    print(f'PASS {len(paths)} files match pinned pstack @ {REV} and explicit local adaptations')
