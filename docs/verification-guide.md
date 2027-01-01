# Verification & AI-Assisted Proof Guide

Because contributors frequently combine **LLM/AI-assisted drafting** with **Python scripts** and **LaTeX (`.tex`)**, our workflow separates *idea generation* from *verification*.

## Recommended Workflow

1. **Draft in `.tex`**: Write the mathematical claim and proof skeleton in `proofs/<track>/` using `proofs/templates/proof_template.tex`.
2. **Declare AI assistance clearly**: Record which tools were used and flag any unverified lemma or heuristic step explicitly (`TODO`, `GAP`, or `CONJECTURE`).
3. **Verify independently in Python**: Put reproducible checks in `verification/<package>/`—preferring exact symbolic arithmetic (`sympy`) over pure floating-point tests where feasible.
4. **Open a Pull Request**: GitHub Actions automatically runs `pytest` on `verification/` and checks that the MyST site builds cleanly.

## Exact vs. Numerical Checks

| Check Type | Recommended Library | What to State |
|---|---|---|
| Symbolic / Exact | `sympy` | Exact algebraic identity or parameter range verified |
| Numerical | `numpy` / `scipy` | Graph sizes tested, floating-point tolerance (e.g., `atol=1e-10`), random seed if applicable |

## Adding Comments (Giscus)

Once the repository is public and **GitHub Discussions** is enabled, you can add **Giscus** to connect each MyST problem page directly to its corresponding Discussion thread without running a separate database.
