from __future__ import annotations
import json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
errors: list[str] = []
try:
    manifest = json.loads((root / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
except Exception as exc:
    print(f'Invalid JSON: {exc}')
    sys.exit(1)
if manifest.get('version') != '3.0.3': errors.append('Manifest version must be 3.0.3')
for forbidden in ['.mcp.json', 'connector', 'revit-local-addin', 'hooks']:
    if (root / forbidden).exists():
        errors.append(f'Skills-only bundle must not contain: {forbidden}')
skills = sorted((root / 'skills').glob('*/SKILL.md'))
if len(skills) != 73: errors.append(f'Expected 73 skills, found {len(skills)}')
for skill in skills:
    text = skill.read_text(encoding='utf-8')
    m = re.search(r'^---\s*\nname:\s*([a-z0-9-]+)\s*\ndescription:\s*.+\n---', text, re.S)
    if not m:
        errors.append(f'Invalid skill front matter: {skill.relative_to(root)}')
    elif m.group(1) != skill.parent.name:
        errors.append(f'Skill name does not match folder: {skill.relative_to(root)}')
    if len(text) < 500:
        errors.append(f'Skill too short: {skill.relative_to(root)}')
for required in [
    'README.md', 'DIRECTORY_LISTING.md', 'LICENSE', 'LICENSE-CODE-MIT.md', 'THIRD_PARTY_NOTICES.md', 'TRADEMARKS.md',
    'PROFESSIONAL_AND_REGULATORY_LIMITS.md', 'TERMS_OF_USE_TEMPLATE.md', 'CONTACT_AND_SUPPORT.md', 'PRIVACY.md',
    'PUBLICATION_GATES.md', 'LEGAL_RELEASE_AUDIT.md', 'EXAMPLES.md', 'examples/sample-data.json',
    'docs/skill-catalogue.md', 'docs/revit-bim-deep-workflows.md',
]:
    if not (root / required).exists(): errors.append(f'Missing required file: {required}')
# Confirm the QS file is a workflow guide, not a reproduced ranking table.
qs_text = (root / 'docs' / 'qs-architecture-built-environment-top-50-2026.md').read_text(encoding='utf-8')
if 'Massachusetts Institute of Technology' in qs_text or '| QS subject rank |' in qs_text:
    errors.append('QS ranking rows/data must not be embedded in the package')
if 'topuniversities.com/data-copyright' not in qs_text:
    errors.append('QS data copyright notice link missing')
if errors:
    print('\n'.join('ERROR: ' + e for e in errors))
    sys.exit(1)
print(f'PASS: manifest, {len(skills)} skill modules, skills-only scope and required release files')
