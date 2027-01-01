# Open Quantum Walk Problems

An open, community-driven research repository for discussing and verifying open problems in **quantum walks**, bridging combinatorics, theoretical physics, and computer science.

This hub is **separate from** Musung Kang's personal [Research Notes Blog](https://soorig.github.io/research-blog-qc/). It is structured specifically for **independent contributions**, **AI-assisted proofs**, **`.tex` drafts**, and **reproducible Python verification scripts**.

## Active Tracks

1. **Viren's Conjecture (and Path Case Verification)**
   - Overview & problem status: `docs/problems/viren-conjecture.md`
   - Proof drafts (`.tex`): `proofs/viren-conjecture/`
   - Computational verification (`.py`): `verification/viren-path-case/`
2. **Uniform Average Mixing on Distance-Regular Graphs (diameter > 2)**
   - Generalizing `[2610.10017]` (*Moment Methods for Uniform Average Mixing on Strongly Regular Graphs*) from SRGs (diameter 2) to distance-regular graphs of diameter > 2.
   - Overview & problem status: `docs/problems/drg-uniform-mixing.md`
   - Proof drafts (`.tex`): `proofs/drg-uniform-mixing/`
   - Computational verification (`.py`): `verification/drg-uniform-mixing/`

## Repository Layout

```text
Open-Quantum-Problem/
├── myst.yml                     # MyST / Jupyter Book configuration
├── references.bib               # Shared BibTeX bibliography
├── CONTRIBUTING.md              # Independent contribution & AI-assisted proof rules
├── requirements.txt             # Python dependencies for verification scripts
├── docs/                        # Web-rendered MyST Markdown pages
│   ├── index.md
│   ├── verification-guide.md
│   ├── problems/
│   │   ├── viren-conjecture.md
│   │   └── drg-uniform-mixing.md
│   └── sessions/
│       └── kickoff.md
├── proofs/                      # Canonical LaTeX (.tex) drafts & templates
│   ├── templates/
│   │   └── proof_template.tex
│   ├── viren-conjecture/
│   └── drg-uniform-mixing/
├── verification/                # Reproducible Python scripts & pytest checks
│   ├── test_smoke.py
│   ├── viren-path-case/
│   └── drg-uniform-mixing/
└── .github/
    ├── workflows/
    │   ├── deploy-myst.yml      # Build & deploy MyST site to GitHub Pages
    │   └── verify-python.yml    # Run pytest on PRs and pushes
    └── PULL_REQUEST_TEMPLATE.md
```

## Quick Start (Local)

### 1. Run Python verification tests
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

### 2. Preview the MyST / Jupyter Book site
Requires Node.js (for `mystmd` CLI):
```bash
npm install -g mystmd
myst start
```

## Contributing & Credit

All contributors retain authorship and credit for their independent notes, `.tex` drafts, and verification code. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a Pull Request or Discussion thread.

## License

- Documentation & notes: CC-BY-4.0 (unless noted otherwise by the contributor in a specific file).
- Verification code: MIT License (recommended for submitted packages unless otherwise specified).
