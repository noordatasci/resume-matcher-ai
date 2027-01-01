# Resume Matcher AI | Week 1

Generate fictional hiring records and run the reproducibility checks on a laptop CPU. No API keys or external datasets are used.

## Three-step setup

From the extracted project or cloned repository root, use CPython 3.12.

1. Create a virtual environment with `python -m venv .venv`. Activate it with `.venv\Scripts\activate.bat` in Windows Command Prompt or `source .venv/bin/activate` on Linux/macOS.
2. Install dependencies with `python -m pip install -r requirements.txt`. For Week 1 alone, `python -m pip install pytest==8.4.2` is sufficient. FastAPI, Pydantic and scikit-learn are reserved for later milestones.
3. Run `python reproduce.py`. This overwrites the three generated files using seed 42 and runs the tests. Run just the tests with `python -m pytest -q`.

Expected counts and test result

```text
candidates 300
jobs 60
outcomes 1200
4 passed
```

## Data and verification

Each file in `data/synthetic/` has one UTF-8 JSON object per line. Candidates have a city, experience, noisy skills and a short resume. Jobs have required and preferred skills. Outcomes join the two by ID and include application time and a binary shortlist label. Dates use UTC from January through June 2026.

Each candidate applies for two jobs in their target field and two outside it. Shortlisting uses skill overlap, capped experience and seeded randomness. These artificial labels are for software testing only. They cannot validate real hiring decisions.

A local random generator, fixed dates, stable ordering and LF line endings keep output reproducible. Tests compare two processes with different hash seeds against the seed-42 SHA-256 manifest. To try a different seed without touching the reference files, run `python src/matcher/data_gen.py --seed 7 --output data/demo`.

## Submission

In your GitHub repository, start from the default branch with an initial commit. Clone it, run `git switch -c feat/w1-repo-bootstrap`, then copy the project contents including hidden configuration files into the clone. Review `git status` before staging. Keep any existing repository configuration you need.

```sh
git add README.md .gitignore .gitattributes .env.example src tests data/synthetic requirements.txt pytest.ini reproduce.py checksums.sha256
git diff --cached --stat
git commit -m "Bootstrap resume matcher and verify deterministic synthetic data"
git push -u origin feat/w1-repo-bootstrap
```

Open a pull request to the default branch. Use the summary below, review the changes, then merge once checks pass. Paste the actual repository and PR links plus the summary into the Work Area.

### PR summary

- Added a Python project with pinned dependencies and a one-command reproduction script.
- Generated 300 candidates, 60 jobs and 1,200 unique applications across six months.
- Included skill aliases, inconsistent casing, extra spaces and sparse graduate profiles.
- Verified seed-42 byte equality, file checksums, record relationships and timestamp ordering.
