"""Create fictional hiring records for January through June 2026."""
import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from random import Random

START = datetime(2026, 1, 1, tzinfo=timezone.utc)
ROLES = [
    ("Data Analyst", ["SQL", "Excel", "Python", "Power BI", "Tableau"]),
    ("Backend Developer", ["Python", "SQL", "FastAPI", "Docker", "Redis"]),
    ("Frontend Developer", ["JavaScript", "React", "CSS", "TypeScript", "Node.js"]),
    ("Data Engineer", ["SQL", "Python", "Spark", "Airflow", "Docker"]),
    ("ML Engineer", ["Python", "scikit-learn", "SQL", "PyTorch", "Docker"]),
    ("Full Stack Developer", ["Node.js", "JavaScript", "SQL", "React", "Redis"]),
]
ALIASES = {"Node.js": "NodeJS", "JavaScript": "JS", "scikit-learn": "sklearn",
           "Power BI": "PowerBI", "Python": "python "}
CITIES = ["Hyderabad", "Karachi", "Lahore", "Islamabad", "Multan", "Peshawar"]


def stamp(minute):
    return (START + timedelta(minutes=minute)).isoformat()


def generate_dataset(seed=42):
    rng = Random(seed)
    candidates, jobs, outcomes = [], [], []
    posted = []
    for i in range(60):
        title, stack = ROLES[i % len(ROLES)]
        extra = rng.sample(stack[2:], 3)
        posted.append(rng.randrange(150 * 1440))
        jobs.append(dict(job_id=f"J{i+1:03}", title=title,
                         required_skills=stack[:2] + extra[:1],
                         preferred_skills=extra[1:], created_at=stamp(posted[i])))

    for i in range(300):
        cid = f"C{i+1:03}"
        role = rng.randrange(len(ROLES))
        title, stack = ROLES[role]
        years = rng.choice([0, 0, 1, 2, 3, 4, 5, 7, 9, 12])
        skills = rng.sample(stack, rng.randint(1 if years == 0 else 2, 5))
        raw = [rng.choice([s, s.lower(), s.upper(), ALIASES.get(s, s), f" {s} "])
               for s in skills]
        intro = "Fresh graduate" if not years else f"{years} years of experience"
        candidates.append(dict(candidate_id=cid, city=rng.choice(CITIES),
                               years_exp=years, raw_skills=raw,
                               resume_text=f"{intro}. Target role: {title}. Skills: {', '.join(raw)}."))
        # Two applications in the target field and two outside it.
        same = list(range(role, 60, len(ROLES)))
        other = [j for j in range(60) if j not in same]
        for j in rng.sample(same, 2) + rng.sample(other, 2):
            job = jobs[j]
            matches = sum(s in skills for s in job["required_skills"])
            probability = 0.06 + 0.21 * matches + 0.025 * min(years, 6)
            minute = posted[j] + rng.randint(1, 30 * 1440)
            outcomes.append(dict(candidate_id=cid, job_id=job["job_id"],
                                 applied_at=stamp(minute), shortlisted=int(rng.random() < probability)))
    return dict(candidates=candidates, jobs=jobs, outcomes=outcomes)


def write_dataset(data, folder):
    folder.mkdir(parents=True, exist_ok=True)
    for name, rows in data.items():
        with (folder / f"{name}.jsonl").open("wb") as stream:
            for row in rows:
                line = json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
                stream.write((line + "\n").encode("utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=Path("data/synthetic"))
    args = parser.parse_args()
    data = generate_dataset(args.seed)
    write_dataset(data, args.output)
    for name, rows in data.items():
        print(name, len(rows))
