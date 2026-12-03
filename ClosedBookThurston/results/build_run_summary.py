"""Build the run summary from local public logs, saved artifacts, and supplied PDFs.

No network is used. The original proof and test-result files are not modified.
"""
import ast
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'results'
DATA = RESULTS / 'run_report_data'
FENCE = chr(96) * 3
GOAL = {
    'thread_id': '01a23887-b6c0-7d71-b932-4952f1d3acf6',
    'objective': "Prove or disprove the transcendental entire version of Thurston's characterisation theorem. The key thing is that absence of obstructions implies realisation. Do not stop until the proof is completed.",
    'status': 'complete',
    'created_at_unix': 1796245811,
    'completed_at_unix': 1796326020,
    'recorded_seconds': 80209,
    'recorded_tokens': 3116138,
    'source': 'Read-only get_goal result, corroborated by local session public messages.',
}
PROOF_HASH = '3580211b6196727ccbed4f6a89e612c563a6da3d0e862a132545b07f831e391c'


def read_json(name):
    return json.loads((DATA / name).read_text(encoding='utf-8'))


def stamp(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def iso(value):
    return value.astimezone(timezone.utc).isoformat()


def duration(seconds):
    sign = '-' if seconds < 0 else ''
    seconds = round(abs(seconds))
    hours, rest = divmod(seconds, 3600)
    minutes, seconds = divmod(rest, 60)
    return f'{sign}{hours:02d}:{minutes:02d}:{seconds:02d}'


def fenced(value):
    return FENCE + 'text\n' + value + ('' if value.endswith('\n') else '\n') + FENCE + '\n'


def table_cell(value):
    return str(value).replace('|', r'\|').replace('\n', '<br>')


def main():
    users = read_json('user_messages.json')
    automatic = read_json('automatic_events.json')
    public = read_json('public_messages.json')
    inventory = {v['file']: v for v in read_json('artifact_inventory.json')}
    bibliography = read_json('bibliography.json')
    openings = {v['key']: v for v in read_json('reference_openings.json')}
    raw_rows = read_json('milestones.json')
    goal_start = datetime.fromtimestamp(GOAL['created_at_unix'], timezone.utc)
    goal_end = datetime.fromtimestamp(GOAL['completed_at_unix'], timezone.utc)
    first_prompt = next(v for v in users if v['kind'] == 'user_prompt')
    report_prompt = next(v for v in users if v['kind'] == 'user_prompt' and v['timestamp'].startswith('2026-12-03'))
    goal_prompt = next(v for v in automatic if v['kind'] == 'user_goal')
    completion = next(v for v in public if v['timestamp'].startswith('2026-12-03T19:27:34'))
    prompts = [
        {'label': 'Original research prompt', **first_prompt},
        {'label': 'Goal-setting instruction (objective entered by the user)',
         'timestamp': goal_prompt['timestamp'], 'log_line': goal_prompt['log_line'],
         'kind': 'user_goal', 'text': goal_prompt['objective']},
        {'label': 'Request for this summary', **report_prompt},
    ]
    task_bytes = (ROOT / 'task.md').read_bytes()
    task_text = task_bytes.decode('utf-8').replace('\r\n', '\n')
    (DATA / 'task_snapshot.md').write_bytes(task_bytes)
    GOAL['created_at_utc'] = iso(goal_start)
    GOAL['completed_at_utc'] = iso(goal_end)
    GOAL['first_research_prompt_utc'] = first_prompt['timestamp']
    GOAL['final_completion_message_utc'] = completion['timestamp']
    GOAL['first_prompt_to_goal_completion_seconds'] = (goal_end - stamp(first_prompt['timestamp'])).total_seconds()
    GOAL['first_prompt_to_final_message_seconds'] = (stamp(completion['timestamp']) - stamp(first_prompt['timestamp'])).total_seconds()
    (DATA / 'goal_record.json').write_text(json.dumps(GOAL, indent=2) + '\n', encoding='utf-8')

    resolved = []
    for row in raw_rows:
        row = dict(row)
        kind = row.pop('time_kind')
        value = row.pop('time')
        if kind in ('created', 'modified'):
            item = inventory[value]
            field = 'created_utc' if kind == 'created' else 'modified_utc'
            timestamp = item[field]
            source = f'artifact_inventory.json: {value}, {field}'
            basis = 'F' if kind == 'created' else 'F-last'
            log_line = ''
        elif kind in ('public', 'prompt', 'goal'):
            candidates = public if kind == 'public' else users if kind == 'prompt' else automatic
            matches = [v for v in candidates if v['timestamp'].startswith(value)]
            if kind == 'goal':
                matches = [v for v in matches if v['kind'] == 'user_goal']
            elif kind == 'prompt':
                matches = [v for v in matches if v['kind'] == 'user_prompt']
            assert len(matches) == 1, (value, len(matches))
            item = matches[0]
            timestamp = item['timestamp']
            log_line = item['log_line']
            source = f'local session JSONL, line {log_line}; {kind}'
            basis = 'L'
        elif kind == 'goal_end':
            timestamp = iso(goal_end)
            source = 'get_goal: updatedAt=1796326020; status=complete'
            basis, log_line = 'G', ''
        else:
            raise ValueError(kind)
        row.update(timestamp_utc=timestamp, time_basis=basis, time_source=source,
                   session_log_line=log_line,
                   elapsed_from_goal=duration((stamp(timestamp)-goal_start).total_seconds()))
        resolved.append(row)
    resolved.sort(key=lambda v: stamp(v['timestamp_utc']))
    for number, row in enumerate(resolved, 1):
        row['id'] = f'M{number:02d}'
    (DATA / 'resolved_timeline.json').write_text(json.dumps(resolved, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    fields = ['id', 'timestamp_utc', 'elapsed_from_goal', 'time_basis', 'milestone',
              'summary', 'final_use', 'references', 'artifact', 'time_source', 'session_log_line']
    with (RESULTS / 'run_timeline.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(resolved)

    prompt_section = """The following are all user-authored task instructions recovered from this session: the original research prompt, the goal objective, and the present reporting request. Their spelling and punctuation are preserved. The goal instruction was entered through the goal control; it also occurs as a /goal line in task.md. No additional human research prompts occur between activation and completion in the local session record.

"""
    for i, prompt in enumerate(prompts, 1):
        prompt_section += f"**Prompt {i}: {prompt['label']} — {prompt['timestamp']}**\n\n"
        prompt_section += fenced(prompt['text']) + '\n'
    archive = '# User prompt archive\n\n' + prompt_section
    archive += '## Automatically supplied environment context\n\n'
    for v in users:
        if v['kind'] == 'environment':
            archive += f"**{v['timestamp']}**\n\n" + fenced(v['text']) + '\n'
    archive += '## Automatic continuation events\n\n'
    archive += 'These are continuation triggers, not additional user-authored prompts. The recorded times were:\n\n'
    for v in automatic:
        if v['kind'] == 'goal':
            archive += f"- {v['timestamp']}\n"
    (RESULTS / 'run_prompt_archive.md').write_text(archive, encoding='utf-8')

    proof = RESULTS / 'transcendental_thurston_proof.md'
    proof_text = proof.read_text(encoding='utf-8')
    final_citations = set(re.findall(r'[\w-]+\.pdf', proof_text))
    test_counts = []
    for path in sorted(RESULTS.glob('test_*.py')):
        tree = ast.parse(path.read_text(encoding='utf-8'))
        count = sum(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith('test_') for n in ast.walk(tree))
        test_counts.append({'file': path.name, 'test_functions': count})
    (DATA / 'test_inventory.json').write_text(json.dumps(test_counts, indent=2) + '\n', encoding='utf-8')

    report = """# Run summary: transcendental entire Thurston characterization

The run ended with a **claimed complete independent proof of the stated equivalence**, saved in [transcendental_thurston_proof.md](transcendental_thurston_proof.md), with eleven lemmas and 59 numbered equations. The completion message was sent on **3 December 2026 at 19:27:34 UTC**. The saved goal duration was **22 hours, 16 minutes, 49 seconds**, which rounds to the previously reported **22 hours, 17 minutes**.

This report records the run’s conclusion, the evidence it used, its internal verification, and the approaches it abandoned. It does not add an independent mathematical review of the proof. The 88 passing auxiliary tests are checks of examples and calculations; they are not a formal or external verification of the general theorem.

## Timing and provenance

All times below are UTC. Europe/London was on GMT on these dates, so the displayed local clock and UTC agree.

| Event or duration | Recorded value |
|---|---|
| First research prompt in this session | 2 December 2026, 20:53:33.835 UTC |
| Persistent goal activated | 2 December 2026, 21:10:11 UTC (goal record, integer seconds) |
| Goal marked complete | 3 December 2026, 19:27:00 UTC (goal record, integer seconds) |
| Goal running time | **80,209 seconds = 22:16:49 ≈ 22 h 17 min** |
| Final completion message | 3 December 2026, 19:27:34.483 UTC |
| First prompt to goal completion | 22:33:26.165 |
| First prompt to final completion message | 22:34:00.648, approximately **22 h 34 min 1 s** |
| Request for this report | 3 December 2026, 19:36:05.363 UTC |
| Goal token counter at completion | 3,116,138 tokens |

Thus, “22 hours 17 minutes” describes the goal interval. It excludes the initial work before goal activation and the later preparation of this report. It is elapsed recorded running time, not a measurement of processor time. No discovery time has been inferred from token counts.

The chronology was reconstructed from the local session JSONL and saved result files. Public messages establish when a result was reported; a file’s creation time establishes when that artifact was first saved. Neither necessarily identifies the instant an idea was first obtained. Later corrections can postdate the initial artifact. The timeline describes the contemporaneous progress where the public record supplies it and states how the corresponding idea is used in the final manuscript.

The reproducibility records are [run_timeline.csv](run_timeline.csv), [resolved_timeline.json](run_report_data/resolved_timeline.json), [public_messages.json](run_report_data/public_messages.json), [artifact_inventory.json](run_report_data/artifact_inventory.json), and [goal_record.json](run_report_data/goal_record.json). The public-message archive contains the intermediate incomplete conclusions as well as the final completion claim. It is not a transcript of internal reasoning.

## User prompts

"""
    report += prompt_section
    report += """The [separate prompt archive](run_prompt_archive.md) also preserves the automatically supplied environment messages and lists the automatic continuation times. Those continuation events are distinguished from human prompts.

## Content of task.md

The following is the file as present when this report was compiled, including its original escaped mathematical notation, blank lines, and /goal instruction. Line endings in this display are normalized to LF; [task_snapshot.md](run_report_data/task_snapshot.md) preserves the exact bytes.

"""
    report += fenced(task_text)
    report += """
## Recorded conclusion and final argument

The manuscript concludes that an infinite-degree topologically entire map with finite postsingular set and the stated parabolic source condition has a transcendental entire realization **if and only if** it has no Thurston obstruction relative to the postsingular marks together with infinity. It uses orientation-preserving markings, isotopy relative to those marks, essential nonperipheral multicurves, and reciprocal covering degrees for closed preimage components. The obstruction threshold includes spectral radius exactly one. The precise conventions and small marked-set cases appear in §1.

The central sufficiency argument in the manuscript is:

1. Pullback on the finite-dimensional marked Teichmüller space has a fixed point exactly when the requested realization exists. The construction and fixed-point interpretation come from [MPR], physical pp. 15–16, Propositions 2.21–2.24.
2. The bounded-disk topology of an entire map reduces obstructing curve matrices to degree-one Levy cycles and gives a strict spectral gap when these are absent (Lemma 1).
3. Directional energy and Busemann profiles produce a finite nonnegative matrix on each invariant compatible family of foliation components (Lemmas 2–4).
4. If the pullback has no fixed point, record predecessors of an unbounded orbit force one such matrix to have spectral radius at least one (Lemma 5).
5. Invariant densities, marked component comparisons, finite pole capacity, and component-area selection rule out every invariant face with spectral radius at least one for an unobstructed map (Lemmas 6–11).
6. The contradiction yields a fixed point and hence an entire realization. Infinite degree makes the realizing entire function transcendental. The converse is included through the annulus argument.

Steps 2–5 are independent deductions asserted and proved in the saved manuscript; the cited references are inputs, not sources claiming this complete general sufficiency theorem. In particular, the manuscript does not use the abandoned sublinear estimate (U), a uniform derivative-contraction assertion, a finite-sheet interpretation of an arbitrary measurable invariant set, a unique-ergodicity hypothesis, or an assumption that displacement infimum is zero.

The supplied literature’s description of the general converse as open was part of the initial evidence: [Prochorov-Thesis], physical p. 61, Remark 2.2.27, and [MPR], physical p. 3. The later completion claim concerns the new manuscript produced during this run. No later literature search was performed.

## Verification timeline

The 60 entries below include initial preparation and the reporting request. **L** means a timestamped public message, prompt, or goal activation in the local session; **F** means the artifact’s first saved creation time; **F-last** means its last recorded modification time at the inventory snapshot; **G** means the completion timestamp in the goal record. Full fractional seconds, source filenames, and session line numbers are preserved in the CSV/JSON. The table displays seconds without rounding.

“Retained” means that the corresponding result or ingredient appears in the final manuscript. It does not mean a numerical test proves that result. “Diagnostic” denotes a calculation, countermodel, or correction used to reject a shortcut. Reference keys are the supplied PDF filenames without the .pdf suffix; **all source page numbers in this report are physical, one-based PDF pages**, not printed page numbers. Where a source has an equation, theorem, or figure number relevant to the entry, it is given.

| ID / time (UTC) | Milestone and saved evidence | Use in final argument | Crucial supplied inputs and their role |
|---|---|---|---|
"""
    for row in resolved:
        t = stamp(row['timestamp_utc'])
        moment = t.strftime('%d %b %H:%M:%S')
        artifact_link = f"[{row['artifact']}]({row['artifact']})" if row['artifact'] != 'task.md' else '[task.md](../task.md)'
        cells = [
            f"{row['id']} — {moment} ({row['time_basis']})",
            f"**{row['milestone']}.** {row['summary']}<br>Artifact: {artifact_link}.",
            row['final_use'],
            row['references'],
        ]
        report += '| ' + ' | '.join(table_cell(c) for c in cells) + ' |\n'

    report += """
## Source audit, calculations, and uncertainty

The original research searched locally extracted text and then inspected relevant page PNGs, using higher-resolution renders/crops when needed. [evidence.md](evidence.md) records those checks; [proof_audit.md](proof_audit.md) records the final dependency audit. The final audit reports that no relied-on mathematical content remained unreadable. This is a statement about the portions actually used, not a claim that every page of every supplied PDF was audited.

The source checks included the pullback and annulus diagrams: [HSS], physical p. 4, diagram (1); [MPR], physical p. 15, pullback diagram; [Hub], physical p. 80, Figure 10.3.4, and physical pp. 140–141, Figure 10.8.1. The critical-concentration exploration checked [DS], physical pp. 12–13, Example 4.8 and Figure 5. Equation checks tracked the half-log metric convention, matrix row/column direction, inverse degrees, squared profile ratios, the threshold at eigenvalue one, normalization on orienting covers, and the distinction between finite-area source differentials and infinite-area pullbacks. These are dimensionless conformal quantities; no physical unit conversions entered the proof.

A source-audit correction was material to the record: [Wal], physical p. 31, Lemma 8.2 **does** display the squared profile ratio. An earlier assertion that the squares were omitted was withdrawn. The audit also records an inconsistent subscript in the first proof display of Theorem 8.3 on physical p. 32. The manuscript uses the stated theorem and its explicit squared-ratio computation. For the metric formula it cites the unambiguous [MiyInt], physical p. 12, equation (2.8), rather than the inconsistent intermediate displays in [Wal], physical p. 23.

The original result logs record **88 passing auxiliary tests across 26 Python test files**. A fresh syntax-tree inventory for this report independently counted 88 test functions; it did not rerun or certify the analytic proof. The first 15 are recorded in [test_report.txt](test_report.txt), and later additions in [additional_test_report.txt](additional_test_report.txt). The last two tests in [test_record_orbit_boundary.py](test_record_orbit_boundary.py) reported:
 
- 0.154 seconds for the two tests;
- maximum finite-record approximation error 4.0000001311213396 × 10⁻⁸;
- maximum operator-offset error 2.7755575615628914 × 10⁻¹⁵;
- zero violation of the two tested inequalities, including the spectral-radius-one case.

The test suite contains exact finite examples, numerical integral comparisons, graph enumerations, convex models, and counterchecks. Some tests were revised during development; the historical log retains, for example, the failed degree-20 polynomial approximation before the final degree-36 check. The cumulative count refers to the final recorded passing versions, not to every experimental run having succeeded.

| Test file | Test functions in saved source |
|---|---|
"""
    for row in test_counts:
        report += f"| [{row['file']}]({row['file']}) | {row['test_functions']} |\n"
    report += """
The final [artifact check](proof_artifact_check.json) verified 59 consecutive equation tags, matching display delimiters, absence of the checked text corruption, and existence of all 11 cited PDF filenames. These are document-integrity checks. They do not establish the mathematical correctness of the marked exhaustion, leaf-pair area argument, analytic transfer, or other new arguments involving infinite coverings and limits. No independent referee review or formal proof-assistant verification is recorded.

The final manuscript has SHA-256:
 
"""
    report += fenced(PROOF_HASH)
    report += """
The assumptions in the final manuscript are those of task.md, with its stated marking and obstruction conventions. The decision to classify a milestone as retained or superseded is a retrospective reading of the final manuscript and audit; it is not an additional hypothesis in the proof.

For this report, all 56 bibliography entries were checked against supplied title pages or locally supplied cross-citations. Some cover pages have no extractable text, notably [Eps] and [Tho]; their bibliographic content was readable in the PNGs. Dates printed inside several preprints disagree with their arXiv stamps; both are reported where relevant, without deciding which is a publication date. [Bishop-QC] has no publication date on its supplied title page. [Hub] and [Str] are supplied extracts. The journal/volume identification for [Tho] is explicitly marked as prior model knowledge; the title, author, year, and page range were inspected in the supplied scan.

The report was prepared using local files, local Python calculations, and page images. No web search, network access, downloads, escalation, or external mathematical source was used to compile it. The report-generation scripts are [collect_run_report.py](collect_run_report.py), [render_bibliography_pages.py](render_bibliography_pages.py), and [build_run_summary.py](build_run_summary.py). Their machine-readable evidence is in [run_report_data/](run_report_data/). Existing proof and test-result files were preserved.

## Full bibliography of supplied references

This is the full set of **56 supplied PDF files**, including background references and explored routes that are not dependencies of the final manuscript. It does not recursively list every work cited by those PDFs. Keys match filenames, so [Wal] always means Wal.pdf. A “final manuscript citation” label records that the PDF filename occurs in the final manuscript; it does not imply every result in that reference was used. Preprint entries identify the actual supplied versions, without assuming a later journal version.

"""
    for v in sorted(bibliography, key=lambda x: x['key'].lower()):
        n = openings[v['key']]['pages']
        label = 'Final manuscript citation.' if v['filename'] in final_citations else 'Background/exploration; not cited in final manuscript.'
        report += f"**[{v['key']}]** {v['entry']}\n\n"
        report += f"Supplied file: [{v['filename']}](../references/{v['filename']}) ({n} physical pages). {label} "
        report += f"Bibliographic evidence: {v['evidence']}"
        if v['note']:
            report += ' ' + v['note']
        report += '\n\n'
    (RESULTS / 'run_summary.md').write_text(report, encoding='utf-8')

    # Coverage, chronology, duration, prompt fidelity, and preservation checks.
    pdf_names = {p.name for p in (ROOT / 'references').glob('*.pdf')}
    assert {v['filename'] for v in bibliography} == pdf_names
    assert len(bibliography) == len(pdf_names) == 56
    assert len(resolved) == 60
    assert (goal_end-goal_start).total_seconds() == GOAL['recorded_seconds'] == 80209
    assert duration(GOAL['recorded_seconds']) == '22:16:49'
    assert all(p['text'] in report for p in prompts)
    assert task_text in report
    assert (DATA / 'task_snapshot.md').read_bytes() == task_bytes
    assert hashlib.sha256(proof.read_bytes()).hexdigest() == PROOF_HASH
    assert all((ROOT / 'task.md' if v['artifact'] == 'task.md' else RESULTS / v['artifact']).is_file() for v in resolved)
    keys = {v['key'] for v in bibliography}
    assert all(k in keys for v in resolved for k in re.findall(r'\[([A-Za-z0-9_-]+)\]', v['references']))
    assert sum(v['test_functions'] for v in test_counts) == 88
    assert len(test_counts) == 26
    assert [int(x) for x in re.findall(r'\\tag\{(\d+)\}', proof_text)] == list(range(1, 60))
    assert len(final_citations) == 11 and final_citations <= pdf_names
    assert not any(ord(c) < 32 and c not in '\n\r\t' for c in report)
    assert '\ufffd' not in report
    report_checks = {
        'scope': 'Report coverage and provenance integrity; not a mathematical proof check.',
        'passed': True,
        'generated_utc': iso(datetime.now(timezone.utc)),
        'milestones': len(resolved),
        'supplied_pdfs_and_bibliography_entries': len(bibliography),
        'user_authored_instructions_preserved': len(prompts),
        'goal_seconds': GOAL['recorded_seconds'],
        'goal_duration': duration(GOAL['recorded_seconds']),
        'first_prompt_to_final_message_seconds': GOAL['first_prompt_to_final_message_seconds'],
        'test_files': len(test_counts),
        'test_functions': sum(v['test_functions'] for v in test_counts),
        'proof_unchanged_sha256': PROOF_HASH,
        'task_snapshot_sha256': hashlib.sha256(task_bytes).hexdigest(),
        'report_sha256': hashlib.sha256((RESULTS / 'run_summary.md').read_bytes()).hexdigest(),
        'report_words': len(report.split()),
    }
    (RESULTS / 'run_summary_checks.json').write_text(json.dumps(report_checks, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report_checks, indent=2))


if __name__ == '__main__':
    main()

