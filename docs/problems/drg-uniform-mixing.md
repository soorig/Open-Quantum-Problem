# Track 2: Uniform Average Mixing on Distance-Regular Graphs

:::{note}
**Status**: Open for theoretical framing, moment-method generalization, and computational testing on small distance-regular graphs.
:::

## Baseline

This track builds on {cite}`arxiv2610_10017` (*Moment Methods for Uniform Average Mixing on Strongly Regular Graphs*).

Strongly regular graphs (SRGs) correspond to the **diameter 2** case and are completely classified *(per maintainer correspondence)*. The goal of this track is to investigate how moment methods generalize to **distance-regular graphs (DRGs) of diameter $> 2$**.

## Proposed Sub-Problems

1. **Formulation for diameter $> 2$**: Document which identities from the SRG ($\text{diameter} = 2$) moment method carry over directly to general Bose–Mesner algebras of diameter $d > 2$.
2. **Intersection array & spectral multiplicity constraints**: Identify the first structural bottleneck beyond diameter 2.
3. **Small testbed families**: Collect reproducible Python checks for well-known distance-regular graphs with diameter $d \ge 3$ under `verification/drg-uniform-mixing/`.

## Where to Contribute

- Proof sketches (`.tex`): `proofs/drg-uniform-mixing/`
- Computational experiments (`.py`): `verification/drg-uniform-mixing/`
- Open questions: **GitHub Discussions** (Track 2)
