# Open Quantum Walk Problems

Welcome to the community hub for **open problems in quantum walks**, designed for researchers across **combinatorics**, **theoretical physics**, and **computer science**.

:::{note}
This repository is **distinct from** Musung Kang's personal [Research Notes Blog](https://soorig.github.io/research-blog-qc/). Every proof draft, note, and verification script submitted here is treated as an **independent contribution** credited to its author(s).
:::

## How This Hub Works

Because many contributors use **AI-assisted proof workflows**, we pair readable web documentation with canonical `.tex` proofs and reproducible Python verification scripts:

- **Canonical Proofs (`.tex`)**: Stored in `proofs/` for clear LaTeX diffs and arXiv-ready drafting.
- **Independent Verification (`.py`)**: Stored in `verification/` and checked automatically via `pytest` on every Pull Request.
- **Open Discussion**: Hosted in **GitHub Discussions** (and optionally embedded per page via Giscus once the repository is public).

## Active Tracks

| Track | Focus | Status |
|---|---|---|
| [Viren's Conjecture](problems/viren-conjecture.md) | Proof efforts and computational verification of the **path case** | Open (awaiting initial verification PR) |
| [DRG Uniform Average Mixing](problems/drg-uniform-mixing.md) | Generalizing {cite}`arxiv2610_10017` from SRGs ($\text{diameter} = 2$) to **distance-regular graphs** ($\text{diameter} > 2$) | Open (problem framing & discussion) |

## Getting Started

1. Read the [Verification & AI-Assisted Proof Guide](verification-guide.md) and `CONTRIBUTING.md`.
2. Review the [Kick-off Session Agenda](sessions/kickoff.md).
3. Submit a Pull Request under `proofs/` or `verification/`, or start a thread in GitHub Discussions.
