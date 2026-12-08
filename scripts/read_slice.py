#!/usr/bin/env python3
"""Read-only, bounded UTF-8 line/JSONL-ID selection; never an ingestion runner."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def ranges(value: str) -> list[tuple[int, int]]:
    result = []
    for part in value.split(','):
        ends = part.split('-', 1)
        a, b = int(ends[0]), int(ends[-1])
        if a < 1 or b < a:
            raise ValueError('lines must be positive ascending ranges')
        result.append((a, b))
    return result


def selected(path: Path, lines: str | None, ids: str | None):
    spans = ranges(lines) if lines else []
    wanted = set(ids.split(',')) if ids else set()
    with path.open(encoding='utf-8-sig') as stream:
        for number, line in enumerate(stream, 1):
            if spans and not any(a <= number <= b for a, b in spans):
                continue
            if wanted:
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if not isinstance(row, dict) or not wanted.intersection(
                    str(row.get(k, '')) for k in ('id', 'candidate_id', 'block_id', 'semantic_unit_id')
                ):
                    continue
            yield line.rstrip('\r\n') + '\n'


def render(path: Path, lines: str | None, ids: str | None, max_tokens: int) -> str:
    # One UTF-8 byte per token is a conservative upper bound, independent of model.
    # Reserve the marker up front; the tool does not claim semantic coverage.
    marker = '\nTRUNCATED\n'
    if max_tokens < len(marker.encode()):
        raise ValueError('max-tokens must be at least 11')
    budget = max_tokens - len(marker.encode())
    output = bytearray()
    for line in selected(path, lines, ids):
        encoded = line.encode('utf-8')
        if len(output) + len(encoded) > budget:
            output.extend(encoded[:max(0, budget - len(output))])
            return output.decode('utf-8', errors='ignore') + marker
        output.extend(encoded)
    return output.decode('utf-8')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--file', type=Path, required=True)
    parser.add_argument('--lines', help='1-based inclusive ranges, e.g. 1-20,35')
    parser.add_argument('--ids', help='comma-separated exact JSONL IDs')
    parser.add_argument('--max-tokens', type=int, default=3000)
    args = parser.parse_args()
    if not args.lines and not args.ids:
        parser.error('select --lines or --ids; whole-file mode is unavailable')
    try:
        print(render(args.file, args.lines, args.ids, args.max_tokens), end='')
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
