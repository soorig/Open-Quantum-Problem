# Contributing Guidelines

Thank you for contributing to **Open Quantum Walk Problems**. Because participants collaborate across combinatorics, theoretical physics, and computing—often using **AI-assisted proof workflows**—this repository follows simple rules to keep contributions **independent, verifiable, and properly credited**.

## 1. Authorship, Credit & Independent Contributions

- **Independent ownership**: Submissions (`.tex` proofs, Python verification packages, counterexamples, or Discussion notes) are treated as **independent contributions** credited directly to their author(s).
- **Attribution**: Include your name, affiliation (optional), date, and preferred citation note at the top of any `.tex` file or verification folder `README.md`.
- **Co-authorship**: Contributing a note, PR, or issue comment here does not imply automatic co-authorship on an external paper, nor does it transfer authorship away from you. Any joint paper effort must be agreed upon explicitly by all involved contributors.

## 2. Where to Put What

- **Conceptual questions, ideas, partial attempts**: Open a **GitHub Discussion** under the relevant track.
- **Proofs and formal arguments**: Place standalone `.tex` files under `proofs/<track>/` (you may copy `proofs/templates/proof_template.tex`).
- **Computational verification packages**: Place Python scripts, tests, and a short `README.md` under `verification/<package-name>/`.
- **Status updates to the web hub**: Edit the corresponding Markdown page under `docs/`.

## 3. AI-Assisted Proof Checklist

When submitting a proof or lemma created with AI assistance, please include a short **Verification Note** in your Pull Request or `.tex` header:

- [ ] **Exact claim stated**: Definitions, graph class restrictions, and quantifiers are unambiguous.
- [ ] **Tool disclosure**: Briefly state which AI/automated tools were used to draft or check parts of the argument (no sensitive prompts needed).
- [ ] **Independent check**: List what was checked by hand, by symbolic algebra, or by Python/numerical script.
- [ ] **No unverified citations**: Every cited theorem, equation, or arXiv ID was verified against its primary source.
- [ ] **Known gaps flagged**: Clearly mark any heuristic step, unproven sub-lemma, or edge case as `CONJECTURE`, `TODO`, or `GAP`.

## 4. Computational Verification Package Checklist

For packages such as the path case verification package:

- [ ] Include a `README.md` explaining what claim/case is verified and how to run it.
- [ ] Pin or list extra dependencies in `requirements.txt` (or a folder-local `requirements.txt`).
- [ ] Add at least one reproducible test discoverable by `pytest` (keep default CI tests fast).
- [ ] Separate exact symbolic checks (e.g., `sympy`) from floating-point numerical checks (and state tolerances).

## 5. GitHub Discussions & Giscus

Once the GitHub repository is public, enable **GitHub Discussions** and optionally connect **Giscus** to the MyST site so readers can comment directly on problem pages.
