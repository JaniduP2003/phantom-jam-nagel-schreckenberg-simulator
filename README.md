# Phantom Jam Nagel–Schreckenberg Simulator

A vectorised NumPy simulation of the Nagel–Schreckenberg cellular automaton on a single-lane ring road, used to find the vehicle density at which free flow breaks down into phantom traffic jams and how driver randomness shifts it.

**[Live demo](https://[your-github-user].github.io/[repository-name]/)** · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/[your-github-user]/[repository-name]/blob/main/notebook/phantom-jam-nagel-schreckenberg-simulator.ipynb)

<!-- Add once it exists: ![Screenshot of the web demo](figures/demo-screenshot.png) -->

## The problem

On busy expressways (for example the Southern Expressway in Sri Lanka), stop-and-go jams appear with no accident or bottleneck. Small random driver slowdowns are amplified through dense traffic and travel backwards as a jam.

**Research question:** at what vehicle density does free flow break down into backward-travelling jams, and how much does driver randomness (slowdown probability `p`) shift this critical density and reduce the maximum flow?

Knowing when bottleneck-free congestion emerges informs speed advisories and capacity planning.

## Quick start

**Notebook:** click the *Open in Colab* badge above, then *Runtime → Run all*. Everything installs in the first cell and runs top-to-bottom in about 10 minutes on a free runtime. Random seeds are set and stated.

**Web demo:** open the [live demo](https://[your-github-user].github.io/[repository-name]/), or download this repository and double-click `docs/index.html`. It runs entirely client-side.

**Run locally (optional):**

```bash
pip install -r requirements.txt
jupyter notebook notebook/phantom-jam-nagel-schreckenberg-simulator.ipynb
```

## Repository layout

| Path | Contents |
|---|---|
| `notebook/` | Colab notebook, `nasch.py` (model) and `experiments.py` (ensembles and checks) |
| `docs/` | GitHub Pages source: `index.html` web demo, `.nojekyll` |
| `data/` | Optional validation data, documented in `data/README.md` |
| `figures/` | Generated plots and screenshots |
| `THEORY.md`, `REFERENCES.md`, `USER_GUIDE.md` | Maths, references, demo guide |

## Using the demo

The demo lets you set at least three parameters (density, slowdown probability `p`, maximum speed), then Start, Pause and Reset the ring road. It shows the road live and reports flow and mean speed, which match the notebook reference result within a stated tolerance. Full guide: [USER_GUIDE.md](USER_GUIDE.md).

## Model and mathematics

A ring road of `L` cells (periodic boundary) holds `N` vehicles, so density is $\rho = N/L$. Each cell is 7.5 m and each step is 1 s. At every step, all vehicles update in parallel:

1. **Accelerate:** $v \leftarrow \min(v + 1,\ v_{max})$
2. **Brake:** $v \leftarrow \min(v,\ d)$, where $d$ is the number of empty cells to the vehicle ahead
3. **Randomise:** with probability $p$, $v \leftarrow \max(v - 1,\ 0)$
4. **Move:** $x \leftarrow (x + v) \bmod L$

With $v_{max} = 5$ (about 135 km/h) as in the original model, the flow is $J = \rho \cdot \overline{v}$. Results are ensembles over at least 30 seeds per $(\rho, p)$ with 95% confidence intervals, after discarding a warm-up transient. Full derivations, assumptions and parameters: [THEORY.md](THEORY.md).

## Verification

Checks are visible in the notebook as `assert` statements with stated tolerances:

- **Deterministic limit ($p = 0$):** $J = \rho\, v_{max}$ for $\rho \le 1/(v_{max}+1)$, otherwise $J = 1 - \rho$.
- **Conservation:** the vehicle count is constant and no two vehicles share a cell, checked every step.
- **Mean-field comparison:** flow for $p > 0$ is compared with the mean-field approximation (and/or the exact $v_{max} = 1$ result).

<!-- Add once it exists: ![Verification plot](figures/verification.png) -->

## Concepts applied

This project applies random variate generation (Bernoulli slowdown draws, seeded random initial placement), Monte Carlo estimation with confidence intervals based on the law of large numbers (error scaling as $N^{-1/2}$), the update rule viewed as a discrete-time Markov chain on lattice configurations, and discrete time-stepping with parallel-update semantics. The simulator is verified against exact and approximate analytic results.

## Results

Pending: will be filled in from the notebook runs.

Planned outputs:

- Fundamental diagram (flow vs density) with confidence bands for several `p`
- Space–time plots showing backward-travelling jams
- Critical density and maximum-flow reduction as functions of `p`
- Jam statistics: lifetime and backward wave speed

## Limitations and future work

- Single lane, identical vehicles and synthetic parameters from the original model, so absolute values are not calibrated to a real expressway.
- Optional validation against NGSIM I-80 / US-101 trajectory data (aggregates only).
- Possible extension: mixed slow and fast vehicles (bus and car) and their effect on the critical density.

## Key references

1. K. Nagel and M. Schreckenberg, "A cellular automaton model for freeway traffic," *J. Phys. I France*, 1992. DOI: 10.1051/jp1:1992277
2. FHWA, Next Generation Simulation (NGSIM) vehicle trajectories, I-80 and US-101. DOI: 10.21949/1504477

Full list: [REFERENCES.md](REFERENCES.md).

## AI assistance

Developed with the help of AI coding and writing assistants. All code was reviewed, run and verified by the author.

## Licence and credits

Code: [MIT](LICENSE). Data: NGSIM trajectories, FHWA, CC BY-SA 3.0 (if used).
