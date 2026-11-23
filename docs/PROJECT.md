# Project Reference: Phantom Jam Nagel–Schreckenberg Simulator

Single source of truth for what we are building. Read this before doing any work.

## 1. What this is

Individual assignment for **SE4042 – Modelling and Simulation of Sciences** (SLIIT, BSc IT Year 4, Semester 1 2026, 20% of module mark). AI use level: **Level 4 – Full AI** (CLEAR framework): AI may do anything, but every use must be logged, all code verified, and the student must be able to defend every equation and line of code in a viva.

- Student: Janidu Pabaasara
- Topic approval request deadline: 16 Nov 2026 · **Final submission: 27 Nov 2026**
- Do not start substantive work on a topic until the lecturer approves it by email (Prof. Kodagoda, nuwan.k@sliit.lk).

## 2. The approved/proposed topic

**Title:** At what density do phantom jams appear on a Sri Lankan expressway? A Nagel–Schreckenberg study

**Area:** 1 – Transportation

**Real-world situation:** On busy expressways (e.g. Southern Expressway), stop-and-go jams appear with no accident or bottleneck, caused by small random driver slowdowns amplified through dense traffic.

**Research question:** At what vehicle density does free flow break down into backward-travelling jams, and how much does driver randomness (slowdown probability `p`) shift this critical density and reduce maximum flow?

**Why it matters:** Knowing when bottleneck-free congestion emerges informs speed advisories and capacity planning.

## 3. Model

Single-lane **ring road** (periodic boundary), Nagel–Schreckenberg (NS) cellular automaton. Parallel update each step, for every vehicle:

1. **Accelerate:** `v ← min(v + 1, v_max)`
2. **Brake:** `v ← min(v, d)` where `d` = empty cells to the vehicle ahead
3. **Randomise:** with probability `p`, `v ← max(v − 1, 0)`
4. **Move:** `x ← x + v` (mod L)

Parameters (from Nagel & Schreckenberg 1992): cell length 7.5 m, time step 1 s, `v_max = 5` (≈ 135 km/h; scaled to expressway speed limit when reporting). Density `ρ = N/L`, flow `J = ρ · mean(v)`.

Implementation: Python, vectorised NumPy (roll/sort-free ring update). Ensemble over **≥ 30 seeds** per (ρ, p) with 95% confidence intervals, discarding a warm-up transient.

### Outputs
- Fundamental diagram (flow vs density) with CI bands for several `p`
- Space–time plots showing backward-travelling jams
- Estimated critical density vs `p`, and max-flow reduction vs `p`
- Jam statistics: jam lifetime, backward wave speed

## 4. Module topics used (need ≥ 3, at least one primary ●)

| Topic | Where it appears |
|---|---|
| Input modelling & random variate generation ● | Bernoulli slowdown draws, seeded RNG, random initial placement |
| Monte Carlo & law of large numbers ● | Ensemble means, CIs over seeds, error ∝ N^(−1/2) |
| Markov chains (DTMC) ○ | NS update is a stochastic DTMC on lattice configurations |
| Time-stepping / numerical schemes ○ | Discrete update rule, stability, parallel-update semantics |

## 5. Verification (assert-based, visible in notebook)

a. **p = 0 deterministic limit:** free flow `J = ρ·v_max` for `ρ ≤ 1/(v_max+1)`; `J = 1 − ρ` above it. Asserted within tolerance.
b. **Conservation:** vehicle count constant, and no two vehicles share a cell, asserted every step.
c. **Mean-field comparison:** p > 0 flow vs mean-field approximation (and/or the exact `v_max=1` result).

## 6. Data / parameters

Synthetic/assumed parameters from the original NS paper (doi:10.1051/jp1:1992277). Optional validation (X4) against FHWA NGSIM I-80/US-101 trajectories (CC BY-SA 3.0), http://doi.org/10.21949/1504477. Aggregates only; no personal data.

## 7. Scope

- **MVP:** verified NS ring-road simulator, fundamental diagram with CIs over ≥ 30 seeds for several `p`, identified jam-onset density.
- **Stretch:** mixed slow/fast vehicles (bus + car) and their effect on critical density.

## 8. Deliverables (due 27 Nov 2026, single ZIP)

| Part | Item | Marks |
|---|---|---|
| A | Google Colab notebook (Python), runs top-to-bottom in ≲10 min on free tier, seeds set, packages installed in first cell | 30 |
| B | PDF report, A4, 11–12 pt, 3,000–4,500 words, IEEE refs (≥ 6, 3 peer-reviewed/classic) | 25 |
| C | Single-page web demo `index.html` (client-side, ≥ 3 params, Start/Pause/Reset, live viz, quantitative output matching notebook within stated tolerance, About panel) | 8 |
| D | ≤ 5 min video, own voice (no AI voice/avatar) | 7 |
| E | AI-use documentation (OneDrive view-only): declaration, log xlsx, transcripts, agent sessions, code provenance, design diary, 400–600 word reflection | 5 |
| X1 | Public GitHub repo + GitHub Pages demo (gate for X2–X6) | 10 |
| X2–X6 | Best 3 of 5, 5 each | 15 |

Intended extensions: X1 public release; X2 Monte Carlo N^(−1/2) log–log + second independent check; X3 mixed slow-vehicle stretch; X4 NGSIM validation (if time); X5 sensitivity sweep over `p`, `v_max`; X6 NumPy vectorisation vs loops speed-up.

### Notebook required structure
1. Title + summary · 2. Problem & question · 3. Model, assumptions, equations (LaTeX) with module topics · 4. Implementation · 5. Verification (visible asserts) · 6. Experiments & results (seeds, CIs) · 7. Discussion & limitations · 8. References

### Report required sections
Title page (with links table) · Abstract · Introduction · Background & related work · Theory & maths (with "Link to module" table) · Commentary on Colab solution · Verification & results · Web demo user guide · Limitations & future work · AI-use statement · Extensions · References.

### Submission ZIP layout
```
SE4042_<StudentID>_<Surname>.zip
├── Report/SE4042_<ID>_<Surname>_Report.pdf
├── Code/ (Notebook.ipynb, requirements.txt, src/, README.md)
├── WebDemo/ (index.html, script.js, style.css)
├── Data/   ├── Figures/   └── LINKS.pdf
```

### OneDrive AI folder (view-only link, not in ZIP)
`SE4042_<ID>_AI_Use/`: 01_AI_Declaration.pdf · 02_AI_Log.xlsx · 03_Transcripts/ · 04_Agent_and_IDE_Sessions/ · 05_Code_Provenance.md · 06_Design_Diary.md · 07_Reflection.pdf

### Public GitHub repo (X1) layout
`README.md`, `LICENSE` (MIT), `notebook/`, `docs/` (Pages source: `index.html`, `.nojekyll`), `USER_GUIDE.md`, `THEORY.md`, `REFERENCES.md`, `data/`, `figures/`, `requirements.txt`. Tag final state `v1.0`.

**X1 hard rule:** the public repo, commits, web page and notebook outputs must NOT mention SE4042, the module name, SLIIT, "assignment", "coursework", the lecturer or the student ID. Use generic "Concepts applied" wording. Note: this `docs/` folder here is a private working doc; the GitHub Pages source is also called `docs/` per spec, so keep this file out of the public repo (or move it) before publishing.

## 8b. Rules to respect while working

- Log every AI interaction (prompt, output, accepted/modified/rejected) — keep a design diary of dated session lines.
- Mark code provenance: AI-generated / AI-modified / human-written.
- Verify all AI code numerically; check every reference (DOI) against the real source. Never fabricate data, results, references or logs.
- Narrate video in own voice.
- Cite starter refs only if actually read: Nagel & Schreckenberg 1992; Treiber, Hennecke & Helbing 2000; Lighthill–Whitham 1955; Richards 1956; Law (Simulation Modeling and Analysis); Metropolis 1953.

## 9. Marking cheat-sheet (Part A, 30)

Correctness 10 · Verification 8 · Experiments & results with uncertainty 7 · Code quality/reproducibility/originality 5. Stochastic results must report seeds and confidence intervals, never single runs.
