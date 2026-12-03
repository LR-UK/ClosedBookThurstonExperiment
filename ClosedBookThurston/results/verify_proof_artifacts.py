"""Check the saved proof's references, numbering and text integrity.

This is an artifact check, not a mathematical proof checker.
"""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parent.parent
proof = root / "results" / "transcendental_thurston_proof.md"
content = proof.read_text(encoding="utf-8")
tags = [int(x) for x in re.findall(r"\\tag\{(\d+)\}", content)]
assert tags == list(range(1, 60))
assert content.count(r"\[") == content.count(r"\]") == 59
assert content.count("$") % 2 == 0
assert not any(ord(c) < 32 and c not in "\n\r\t" for c in content)
assert "\t" not in content
assert "\ufffd" not in content
assert "\u00c3" not in content
references = sorted(set(re.findall(r"[\w-]+\.pdf", content)))
assert all((root / "references" / name).is_file() for name in references)
required = [
    "proof_audit.md",
    "record_orbit_boundary_growth.md",
    "test_record_orbit_boundary.py",
    "record_orbit_boundary_results.json",
    "proof_formatting_report.json",
]
assert all((root / "results" / name).is_file() for name in required)
diagnostics = json.loads((root / "results" / "record_orbit_boundary_results.json").read_text())
assert diagnostics["passed"] and diagnostics["tests_run"] == 2
report = {
    "scope": "Artifact integrity only; not a mathematical proof checker.",
    "passed": True,
    "numbered_equations": len(tags),
    "lines": len(content.splitlines()),
    "words": len(content.split()),
    "reference_files_present": references,
    "proof_sha256": hashlib.sha256(proof.read_bytes()).hexdigest(),
}
(root / "results" / "proof_artifact_check.json").write_text(
    json.dumps(report, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(report, indent=2))
