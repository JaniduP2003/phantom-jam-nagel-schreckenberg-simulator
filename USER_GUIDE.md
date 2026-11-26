# User guide: Phantom Jam Nagel–Schreckenberg web demo

**Open the demo:** https://janidup2003.github.io/phantom-jam-nagel-schreckenberg-simulator/. It runs entirely in your browser (current Chrome, Edge or Firefox). Nothing is installed or uploaded.

![Labelled screenshot of the demo](figures/demo-screenshot-labelled.png)

> Draft: the controls below are the planned ones. Check them against `docs/index.html` and add the labelled screenshot once the demo is built.

## Controls

| Control | What it does | Range | Default |
|---|---|---|---|
| Density ρ | Share of road cells holding a car (cars / cell) | 0.02 – 0.90 | 0.20 |
| Slowdown probability p | Chance each car randomly slows by 1 per step | 0 – 1 | 0.30 |
| Maximum speed v_max | Speed limit in cells / step (1 cell = 7.5 m, 1 step = 1 s) | 1 – 8 | 5 |
| Start / Pause | Runs or pauses the simulation | — | — |
| Reset | Clears the run and applies the current settings | — | — |

## Reading the outputs

- **Ring road:** each car is a dot on a ring. Clusters of slow or stopped cars are jams. Over time they drift backwards against the direction of travel.
- **Flow J and mean speed:** J is cars passing a point per step (J = ρ · mean speed). It is a running average after a warm-up, so it settles after a few hundred steps. A single run is noisy; the notebook reports 30-run ensembles with 95% CIs.

## Try this

1. Set p = 0 and ρ = 0.05, press Start. Every car cruises at v_max and J settles at 0.25.
2. Raise p to 0.3 and ρ above 0.15, press Start. Jams appear and move backwards; J drops well below the p = 0 value.

## Check against the notebook

With p = 0, ρ = 0.05 and v_max = 5 the demo should give **J = 0.250 ± 0.005**, matching the closed form $J = \rho\, v_{max}$ verified in notebook section 4.1.

## Limitations

- One run, not an ensemble, so J fluctuates for p > 0.
- Single lane, identical cars, ring road with no ramps. Absolute values are not calibrated to a real expressway.
