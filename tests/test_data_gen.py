import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from matcher.data_gen import generate_dataset

ROOT = Path(__file__).resolve().parents[1]


def test_repeatability():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)
    assert run1 == run2
    assert run1 != generate_dataset(seed=43)


def test_identical_files(tmp_path):
    for n in ("1", "2"):
        subprocess.run([sys.executable, "src/matcher/data_gen.py", "--output", str(tmp_path / n)],
                       cwd=ROOT, env=dict(os.environ, PYTHONHASHSEED=n), check=True)
    for line in (ROOT / "checksums.sha256").read_text().splitlines():
        digest, path = line.split()
        name = Path(path).name
        content = (tmp_path / "1" / name).read_bytes()
        assert content == (tmp_path / "2" / name).read_bytes()
        assert hashlib.sha256(content).hexdigest() == digest
        assert [json.loads(row) for row in content.splitlines()] == generate_dataset()[Path(name).stem]


def test_references_and_dates():
    data = generate_dataset()
    ids = {c["candidate_id"] for c in data["candidates"]}
    jobs = {j["job_id"]: datetime.fromisoformat(j["created_at"]) for j in data["jobs"]}
    rows = data["outcomes"]
    assert len(ids) == len(data["candidates"]) == 300
    assert len(jobs) == len(data["jobs"]) == 60
    assert len({(r["candidate_id"], r["job_id"]) for r in rows}) == len(rows) == 1200
    assert {r["shortlisted"] for r in rows} == {0, 1}
    months = set()
    for r in rows:
        assert r["candidate_id"] in ids
        applied = datetime.fromisoformat(r["applied_at"])
        assert jobs[r["job_id"]] < applied
        months.add((applied.year, applied.month))
    assert months == {(2026, m) for m in range(1, 7)}


def test_profile_variation():
    data = generate_dataset()
    people = data["candidates"]
    assert any(p["years_exp"] == 0 and len(p["raw_skills"]) == 1 for p in people)
    assert max(p["years_exp"] for p in people) >= 10
    skills = {s for p in people for s in p["raw_skills"]}
    assert {"Node.js", "NodeJS", "Python", "python "} <= skills
    assert all(p["city"] and p["resume_text"] for p in people)
    for job in data["jobs"]:
        assert job["title"] and job["required_skills"] and job["preferred_skills"]
        assert set(job["required_skills"]).isdisjoint(job["preferred_skills"])
