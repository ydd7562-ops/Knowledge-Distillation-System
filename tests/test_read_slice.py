from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

from scripts import agent_guard, read_slice
from scripts.render_unit_plan import render_plan


class ThinContextTests(unittest.TestCase):
    def test_ranges_union_ids_and_utf8_truncation(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / 'a.jsonl'
            p.write_text(''.join(json.dumps({'id': str(n), 'text': '设计'}, ensure_ascii=False)+'\n' for n in range(1, 8)), encoding='utf-8')
            result = read_slice.render(p, '2-4,3-5', '3,5', 1000)
            self.assertEqual([json.loads(x)['id'] for x in result.splitlines()], ['3', '5'])
            output = read_slice.render(p, '1-7', None, 40)
            self.assertTrue(output.endswith('\nTRUNCATED\n'))
            self.assertLessEqual(len(output.encode('utf-8')), 40)
            self.assertNotIn('\ufffd', output)
            self.assertNotIn('TRUNCATED', read_slice.render(p, '1', None, 1000))

    def test_whole_file_read_denied_and_bounded_allowed(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / 'large.md'
            p.write_text('x\n' * 201, encoding='utf-8')
            commands = [f'Get-Content -Raw "{p}"', f'cat "{p}"', f'type "{p}"', f'Get-Content -LiteralPath "{p}"', f'python -c "from pathlib import Path; print(Path(\'{p}\').read_text())"']
            for cmd in commands:
                with self.subTest(cmd=cmd):
                    self.assertIn('read_slice.py', agent_guard.decision_for({'tool_name': 'exec_command', 'tool_input': {'cmd': cmd}}))
            p.write_text('x' * 100001, encoding='utf-8')
            self.assertIsNotNone(agent_guard.decision_for({'tool_name': 'Read', 'tool_input': {'file_path': str(p)}}))
            self.assertIsNotNone(agent_guard.decision_for({'tool_name': 'Bash', 'tool_input': {'command': f'Get-Content "{p}" -TotalCount 50'}}))
            p.write_text('x\n' * 201, encoding='utf-8')
            for cmd in [f'Get-Content "{p}" -TotalCount 50', f'python scripts/read_slice.py --file "{p}" --lines 1 --max-tokens 100']:
                self.assertIsNone(agent_guard.decision_for({'tool_name': 'Bash', 'tool_input': {'command': cmd}}))

    def test_hook_allows_silently_and_cli_requires_selector(self):
        result = subprocess.run([sys.executable, 'scripts/agent_guard.py'], input=json.dumps({'tool_name': 'Bash', 'tool_input': {'command': 'git status'}}), text=True, capture_output=True)
        self.assertEqual(result.stdout, '')
        result = subprocess.run([sys.executable, 'scripts/read_slice.py', '--file', 'AGENTS.md'], text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)

    def test_hook_emits_deny_json_for_real_large_read(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'large.txt'
            path.write_text('test\n' * 201, encoding='utf-8')
            result = subprocess.run([sys.executable, 'scripts/agent_guard.py'], input=json.dumps({'tool_name': 'Bash', 'tool_input': {'command': f'Get-Content -Raw "{path}"'}}), text=True, capture_output=True)
            self.assertEqual(json.loads(result.stdout)['hookSpecificOutput']['permissionDecision'], 'deny')

    def test_exact_thresholds_and_glob_reader(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'large.txt'
            payload = {'tool_name': 'Bash', 'tool_input': {'command': 'cat *.txt', 'workdir': folder}}
            path.write_text('x\n' * 200, encoding='utf-8')
            self.assertIsNone(agent_guard.decision_for(payload))
            path.write_text('x\n' * 201, encoding='utf-8')
            self.assertIsNotNone(agent_guard.decision_for(payload))
            path.write_text('x' * 100000, encoding='utf-8')
            self.assertIsNone(agent_guard.decision_for(payload))
            path.write_text('x' * 100001, encoding='utf-8')
            self.assertIsNotNone(agent_guard.decision_for(payload))

    def test_template_is_pure_deterministic_and_unit_only(self):
        front = {'title': '测试', 'type': 'term', 'sources': [], 'topic_memberships': [], 'evidence_status': 'source_backed'}
        args = ('id', '04-knowledge/units/terms/example.md', front, [('描述', '受Agent批准的内容')])
        self.assertEqual(render_plan(*args), render_plan(*args))
        with self.assertRaises(ValueError):
            render_plan('id', '02-sources/anything.md', front, [])

    def test_existing_closure_routes_are_repeatable_without_execution(self):
        from scripts.run_sync_closure import build_steps
        args = dict(full=False, changed_paths=['04-knowledge/units/terms/example.md'])
        a, b = build_steps(**args), build_steps(**args)
        self.assertEqual(a, b)
        self.assertEqual(len(a), len({step.name for step in a}))
        self.assertNotIn('run tests', [step.name for step in a])
        self.assertFalse(any('build relation index' == step.name for step in a))
