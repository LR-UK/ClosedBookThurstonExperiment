"""Repair inline delimiters lost while composing the manuscript.

Only the proof manuscript is edited. Display formulas and existing inline
formulas are protected; unescaped balanced parentheses are converted only
when their contents are mathematical. The conversion log is saved for audit.
"""
from pathlib import Path
import json
import re

path = Path(__file__).with_name("transcendental_thurston_proof.md")
source = path.read_text(encoding="utf-8")
out = []
changes = []
i = 0
while i < len(source):
    if source[i] == "$":
        end = source.index("$", i + 1) + 1
        out.append(source[i:end])
        i = end
        continue
    if source.startswith(r"\[", i):
        end = source.index(r"\]", i + 2) + 2
        out.append(source[i:end])
        i = end
        continue
    explicit = source.startswith(r"\(", i)
    if source[i] != "(" and not explicit:
        out.append(source[i])
        i += 1
        continue
    start = i + 1 if explicit else i
    j = start + 1
    depth = 1
    while j < len(source) and depth:
        if source[j] == "(":
            depth += 1
        elif source[j] == ")":
            depth -= 1
        j += 1
    if depth:
        raise ValueError(f"Unmatched plain parenthesis at {i}")
    content = source[start + 1:j - 1]
    escaped_end = content.endswith("\\")
    if escaped_end:
        content = content[:-1]
    math = (
        explicit or escaped_end or any(c in content for c in "\\_^=<>|")
        or bool(re.fullmatch(r"[A-Za-z]'?", content))
        or bool(re.fullmatch(r"\d+/\d+", content))
        or bool(re.fullmatch(r"[A-Za-z]+\([A-Za-z,]+\)", content))
        or content == "T b"
        or bool(re.fullmatch(r"[A-Za-z0-9]+(?:,[A-Za-z0-9]+)+", content))
    )
    if math:
        out.append("$" + content + "$")
        changes.append(content)
    else:
        out.append(source[i:j])
    i = j

result = "".join(out)
assert not any(ord(c) < 32 and c not in "\n\r\t" for c in result)
assert result.count("$") % 2 == 0
assert result.count(r"\[") == result.count(r"\]")
tags = list(map(int, re.findall(r"\\tag\{(\d+)\}", result)))
assert tags == list(range(1, 60)), tags
path.write_text(result, encoding="utf-8")
report_path = Path(__file__).with_name("proof_formatting_report.json")
previous = json.loads(report_path.read_text(encoding="utf-8")) if report_path.exists() else {}
report_path.write_text(
    json.dumps({"converted": previous.get("converted", []) + changes, "numbered_equations": len(tags)}, indent=2) + "\n",
    encoding="utf-8",
)
print(f"Repaired {len(changes)} inline formulas; verified {len(tags)} consecutive equation tags.")
