# Theory and mathematics

## 1. Problem formulation

A single-lane ring road is modelled with the Nagel–Schreckenberg (NaSch) cellular automaton [1]. The question: at what vehicle density does free flow break down into backward-travelling jams, and how far does the random slowdown probability $p$ move that density and cut the maximum flow?

Quantities of interest: density $\rho = N/L$, mean speed $\bar v$, flow $J = \rho\,\bar v$, the density $\rho_c$ where $J$ peaks, the peak flow $J_{max}$, jam-wave speed and jam lifetime.

## 2. Assumptions

1. **Single lane, periodic boundary.** No overtaking, ramps or junctions, so the vehicle count is conserved.
2. **Discrete space, time and speed.** One cell is 7.5 m, one step is 1 s, speeds are integers in $0\dots v_{max}$.
3. **Identical drivers** (except in the mixed-traffic extension, where a share of vehicles has a lower $v_{max}$).
4. **Slowdowns are independent Bernoulli($p$) draws** per vehicle and step, so the update is a Markov chain on lattice configurations.
5. **Drivers react only to the gap ahead** and brake instantly. Collisions cannot happen.

## 3. Model equations

All vehicles update in parallel from the values at the start of the step. Car $N+1$ is car 1 (ring).

$$g_i = (x_{i+1} - x_i - 1) \bmod L$$

$$v_i \leftarrow \min(v_i + 1,\ v_{max}) \quad\to\quad v_i \leftarrow \min(v_i,\ g_i) \quad\to\quad v_i \leftarrow \max(v_i - 1,\ 0)\ \text{ if } \xi_i = 1 \quad\to\quad x_i \leftarrow (x_i + v_i) \bmod L$$

Exact result for $p = 0$:

$$J(\rho) = \begin{cases} \rho\, v_{max}, & \rho \le \rho_c = \dfrac{1}{v_{max}+1} \\[2mm] 1 - \rho, & \rho > \rho_c \end{cases}$$

Exact result for $v_{max} = 1$ and $p > 0$ on an infinite road (used as a second check):

$$J(\rho) = \tfrac{1}{2}\left(1 - \sqrt{1 - 4(1-p)\,\rho\,(1-\rho)}\right)$$

| Symbol | Meaning | Units | Value / range | Source |
|---|---|---|---|---|
| $L$ | road length | cells (7.5 m) | 1000 in most sweeps | chosen |
| $N$ | number of vehicles | vehicles | $\mathrm{round}(\rho L)$ | derived |
| $\rho$ | density | vehicles / cell | 0.02 – 0.98 | swept |
| $v_i$ | speed | cells / step (1 step = 1 s) | $0\dots v_{max}$ | model |
| $v_{max}$ | speed limit | cells / step | 5 baseline (about 135 km/h) | [1] |
| $g_i$ | gap to the car ahead | cells | $0\dots L-N$ | model |
| $p$ | slowdown probability | dimensionless | 0 – 1 | swept |
| $J$ | flow | vehicles / step | 0 – 1 | derived |

## 4. Numerical method

The scheme is an explicit synchronous update: no step size to tune and no stability condition beyond $v_i \le g_i$, which makes collisions impossible. Each run discards a warm-up transient and averages $\bar v$ over the counted steps. Randomness is handled by ensembles: at least 30 independent seeds per point, with the mean and a 95% confidence interval $\bar q \pm t_{0.975,\,n-1}\, s/\sqrt{n}$. The ensemble is vectorised as 2-D arrays (rows = runs), which is the 21–55× speed-up measured in notebook section 5.8.

## 5. Verification

| Check | Expected | Obtained | Pass? |
|---|---|---|---|
| $p=0$, $\rho=0.05$ (4.1) | $J = 0.25$ | 0.2500 | yes |
| $\rho = 1$ gridlock (4.1) | $J = 0$ | 0 | yes |
| Conservation, exclusion, bounds every step (4.1) | hold | hold | yes |
| $p=0$ closed form, 13 densities (4.2) | within $10^{-5}$ | exact | yes |
| $p=1$, 5 densities (4.2) | $J=0$ | 0 | yes |
| Recover hidden $p$ from noisy synthetic data (4.3) | within 0.05 | error $\le 0.01$ | yes |
| Monte Carlo spread vs $N$ (4.4) | slope $\approx -0.5$ | $-0.474$ | yes |
| Loop vs vectorised ensemble (5.8) | within 4 standard errors | agree for $R=10, 30, 100$ | yes |

Figures are saved in `figures/` (notebook outputs).

## 6. Concepts applied

| Concept | Where it is used in this project |
|---|---|
| Random variate generation | Bernoulli slowdown draws and seeded random initial placement (sections 3 and 4) |
| Monte Carlo and the law of large numbers | 30-run ensembles with 95% CIs everywhere (section 5); $N^{-1/2}$ test (4.4) |
| Markov chains | The stochastic update is a Markov chain on lattice configurations (section 2) |
| Discrete time-stepping | Parallel update with a collision-free brake rule (section 3) |
| Calibration against data | Grid-search fit to US-101 measurements and a synthetic recovery test (4.3, 5.3) |

## 7. References

See [REFERENCES.md](REFERENCES.md).
