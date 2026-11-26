# User guide: Phantom Jam Nagel–Schreckenberg web demo

**Open the demo:** https://janidup2003.github.io/phantom-jam-nagel-schreckenberg-simulator/. It runs entirely in your browser (current Chrome, Edge or Firefox). Nothing is installed or uploaded.

![Labelled screenshot of the demo](figures/demo-screenshot-labelled.png)

## Controls

| Control | What it does | Range | Default |
|---|---|---|---|
| Density ρ | Share of road cells holding a car (cars / cell). Restarts the run | 0.02 – 0.98 | 0.25 |
| Braking probability p | Chance each car randomly slows by 1 per step. Applies live | 0 – 1 | 0.30 |
| Speed limit v_max | Cells / step (1 cell = 7.5 m, 1 step = 1 s). Restarts the run | 1 – 10 | 5 |
| Random seed | Same seed, same run. Restarts the run | 0 and up | 0 |
| Simulation speed dial | Steps simulated per second, log scale. Drag, scroll, arrow keys, or the 1 / 10 / 60 / 300 shortcuts; double-click resets. Applies live | 0.1 – 600 | 10 |
| Start / Pause (`Space`) | Runs or pauses the simulation | — | — |
| Step (`S`) | Advances exactly one step | — | — |
| Tap brakes (`B`) | Stops one random car; with p = 0 you can follow the wave it starts | — | — |
| Reset (`R`) | Rebuilds the road with the current settings | — | — |
| Scenarios | Free flow, Phantom jams, Gridlock, Reference: set ρ, p, v_max and start | — | — |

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
