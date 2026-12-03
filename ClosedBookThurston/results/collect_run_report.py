"""Collect public run evidence and supplied-reference metadata, locally only.

Private reasoning and system/developer messages are deliberately not exported.
"""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results' / 'run_report_data'
LOG = Path('C:/Users/Lasse/.codex-closedbook/sessions/2026/12/02/rollout-2026-12-02T20-52-27-01a23887-b6c0-7d71-b932-4952f1d3acf6.jsonl')


def utc(stamp):
    return datetime.fromtimestamp(stamp, timezone.utc).isoformat()


def collect():
    OUT.mkdir(exist_ok=True)
    counts = Counter()
    users, public, writes, goal_events, turns, automatic = [], [], [], [], [], []
    with LOG.open(encoding='utf-8') as stream:
        for number, line in enumerate(stream, 1):
            row = json.loads(line)
            stamp = row.get('timestamp')
            kind = row.get('type')
            p = row.get('payload', {})
            subtype = p.get('type')
            counts[(kind, subtype)] += 1
            if kind == 'event_msg' and subtype == 'user_message':
                users.append({'timestamp': stamp, 'log_line': number, 'text': p.get('message', ''), 'kind': 'user_message'})
            elif kind == 'response_item' and subtype == 'message' and p.get('role') == 'user':
                content = '\n'.join(x.get('text', '') for x in p.get('content', []) if isinstance(x, dict))
                if content.startswith('<codex_internal_context'):
                    source = re.search(r'source="([^"]+)"', content).group(1)
                    item = {'timestamp': stamp, 'log_line': number, 'kind': source}
                    if source == 'user_goal':
                        item['objective'] = re.search(r'User set the goal: "(.*?)"', content, re.S).group(1)
                    automatic.append(item)
                else:
                    users.append({'timestamp': stamp, 'log_line': number, 'text': content, 'kind': 'environment' if content.startswith('<environment_context>') else 'user_prompt'})
            if kind == 'response_item' and subtype == 'message' and p.get('role') == 'assistant' and p.get('phase', p.get('channel')) in ('final', 'final_answer', 'commentary'):
                content = '\n'.join(x.get('text', '') for x in p.get('content', []) if isinstance(x, dict))
                public.append({'timestamp': stamp, 'log_line': number, 'channel': p.get('phase', p.get('channel')), 'text': content})
            if kind == 'event_msg' and subtype in ('task_started', 'task_complete', 'task_completed', 'turn_aborted'):
                turns.append({'timestamp': stamp, 'log_line': number, 'event': subtype, 'turn_id': p.get('turn_id'), 'attribution': p.get('turn_attribution')})
            if kind == 'response_item' and subtype in ('function_call', 'custom_tool_call'):
                args = p.get('arguments', p.get('input', ''))
                if not isinstance(args, str):
                    args = json.dumps(args, ensure_ascii=False)
                if re.search(r'(?:create_goal|update_goal|get_goal)', args) or re.search(r'(?:create_goal|update_goal|get_goal)', p.get('name', '')):
                    goal_events.append({'timestamp': stamp, 'log_line': number, 'name': p.get('name'), 'arguments': args})
                files = sorted(set(re.findall(r'(?:results[/\\])([A-Za-z0-9_.-]+\.(?:md|py|json|txt|csv))', args)))
                if files:
                    writes.append({'timestamp': stamp, 'log_line': number, 'tool': p.get('name'), 'files': files,
                                   'operation': 'mutation' if re.search(r'apply_patch|write_text|write_bytes|Set-Content|Add-Content|Out-File|open\([^\n]*[\x22\x27][wa]', args) else 'reference'})
    for name, data in [('user_messages', users), ('automatic_events', automatic), ('public_messages', public), ('artifact_events', writes), ('goal_events', goal_events), ('turns', turns)]:
        (OUT / (name + '.json')).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    inventory = []
    for path in sorted((ROOT / 'results').glob('*')):
        if path.is_file():
            stat = path.stat()
            inventory.append({'file': path.name, 'created_utc': utc(stat.st_ctime), 'modified_utc': utc(stat.st_mtime), 'bytes': stat.st_size, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
    (OUT / 'artifact_inventory.json').write_text(json.dumps(inventory, indent=2), encoding='utf-8')
    refs = []
    for path in sorted((ROOT / 'references').glob('*.pdf')):
        with pymupdf.open(path) as pdf:
            pages = []
            for p in range(min(4, len(pdf))):
                text_path = ROOT / 'extracted' / path.stem / f'page_{p+1:04d}.txt'
                text = text_path.read_text(encoding='utf-8') if text_path.exists() else pdf[p].get_text()
                pages.append({'physical_page': p+1, 'text': text})
            refs.append({'key': path.stem, 'filename': path.name, 'pages': len(pdf), 'metadata': pdf.metadata, 'opening_pages': pages})
    (OUT / 'reference_openings.json').write_text(json.dumps(refs, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'user_entries': len(users), 'public_messages': len(public), 'artifact_events': len(writes), 'references': len(refs), 'record_types': {str(k): v for k, v in counts.items()}}, indent=2))
    for entry in users:
        print(json.dumps({'timestamp': entry['timestamp'], 'kind': entry['kind'], 'chars': len(entry['text']), 'text': entry['text'][:3500]}, ensure_ascii=False))


if __name__ == '__main__':
    collect()
