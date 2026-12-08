"""Pure unit-card template helper for Agent-approved ingest exact change-sets.

No semantic decisions, filesystem writes, candidate transitions or apply engine.
The caller must validate identity, sources, taxonomy and the exact-plan preconditions.
"""
from __future__ import annotations

import hashlib
import yaml


def render_card(frontmatter: dict, sections: list[tuple[str, str]]) -> str:
    required = {'title', 'type', 'sources', 'evidence_status'}
    if not required.issubset(frontmatter):
        raise ValueError('missing required unit template fields')
    return ('---\n' + yaml.safe_dump(frontmatter, allow_unicode=True, sort_keys=False)
            + '---\n\n' + '\n\n'.join('## ' + title + '\n\n' + body.strip()
                                        for title, body in sections) + '\n')


def render_plan(candidate_id: str, path: str, frontmatter: dict,
                sections: list[tuple[str, str]]) -> dict:
    if not path.startswith('04-knowledge/units/') or '..' in path.split('/'):
        raise ValueError('only unit creation plans are supported')
    content = render_card(frontmatter, sections)
    return {'candidate_id': candidate_id, 'path': path, 'operation': 'create',
            'expected_absent': True, 'content': content,
            'content_sha256': hashlib.sha256(content.encode('utf-8')).hexdigest()}
