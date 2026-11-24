"""
This is a Nagel–Schreckenberg traffic simulator. Cars sit on a circular road (1000 cells). 
Each second, each car speeds up, brakes to avoid hitting the car ahead, randomly slows with probability p, 
then moves. flow() measures average traffic flow at a given density. The bottom block checks the no-randomness 
(p = 0) case against the exact formula.

Units: 1 cell = 7.5 m, 1 step = 1 s, so v = 1 cell/step = 7.5 m/s = 27 km/h.
"""
import numpy as np


def init(L, N, rng):
    """N vehicles on distinct random cells, sorted; v = 0."""
    x = np.sort(rng.choice(L, N, replace=False))
    return x, np.zeros(N, dtype=int)


def step(x, v, L, vmax, p, rng):
    """One parallel NS update. Vehicles never overtake, so array order stays cyclic order."""
    gap = (np.roll(x, -1) - x - 1) % L                  # empty cells ahead (N=1 -> L-1)
    v = np.minimum(np.minimum(v + 1, vmax), gap)        # accelerate, brake
    v = np.where((rng.random(len(x)) < p) & (v > 0), v - 1, v)  # random slowdown
    return (x + v) % L, v                               # move


def flow(rho, p, L=1000, vmax=5, steps=1000, warmup=500, seed=0, check=True):
    rng = np.random.default_rng(seed) # make a random ganarator 
    N = round(rho * L)                # calculate the number of cars N
    x, v = init(L, N, rng)            # gets the return form init returns x and [0,0,0] arry here 
    tot = 0.0
    for t in range(warmup + steps):
        x, v = step(x, v, L, vmax, p, rng)
        if check:  # conservation: N vehicles, no two share a cell
            assert len(np.unique(x)) == N
        if t >= warmup:
            tot += v.mean()
    return (N / L) * tot / steps


if __name__ == "__main__":
    # Verification (a): p=0 -> J = min(rho*vmax, 1-rho), kink at rho = 1/(vmax+1)
    for rho in (0.05, 0.10, 0.15, 0.20, 0.30, 0.50, 0.80):
        J = flow(rho, p=0.0)
        exact = min(rho * 5, 1 - rho)
        assert abs(J - exact) < 1e-3, (rho, J, exact)
    print("p=0 deterministic check passed; conservation asserted every step")
    print("p=0.25 sample: J(0.2) =", round(flow(0.2, 0.25), 4))
