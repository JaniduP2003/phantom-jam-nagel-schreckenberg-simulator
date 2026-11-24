# Starting ground (unconditional truths).

A ring road is a closed loop of cells, and cars are neither created nor destroyed on it. Flow is defined as q=ρv Neither needs caveats, so we start there.

`p` is the random slowdown probability

`q` is the flow:** how many cars pass a fixed point on the road per time step.

# The world has Rules they are

- **Accelerate:** with open road, a driver speeds up gradually toward the limit.
  `new speed = min(speed + 1, v_max)`
- **Brake to the gap:** to avoid a crash, a driver never moves further than the empty space ahead.
  `new speed = min(speed, gap)`
- **Random slowdown:** drivers are imperfect. This is what creates phantom jams.
  `with probability p: new speed = max(speed − 1, 0)`
- **Move:** all cars advance at once.
  `new position = (position + speed) mod L`
  - mod here is to wrap the cerculer road back to itself

> `min()` returns the smaller value, so it acts as a cap. `max()` returns the larger value, so it acts as a floor.
>

- In the p = 0 jammed case, v̄ = (1 − ρ)/ρ. That's the total empty cells (L − N) shared out among N cars, since each car can only move as far as its gap.
    
    - `v̄ = (1 − ρ)/ρ. ` for p = 0

- **Critical density** is the most crowded the road can be while every car still drives at full speed. Add more cars than this and the free flow breaks down into jams.

- **Why p>0 creates phantom jams**. One random brake forces the car behind to brake, then the next, and the disturbance travels backward. This is where the Markov-chain view of the update comes in. 

- A **Markov chain** is a random process where the next state depends only on the current state, not on how the system got there. It has no memory of the past.

- **Monte Carlo** is a way to estimate a number by running a random experiment many times and averaging the results. It's used when the answer is too hard to work out exactly with maths.

    - In the  project, p > 0 has no exact formula for flow. So you run the traffic simulation many times with different random seeds, and each run gives a slightly different flow. Averaging them gives a reliable estimate.

- ![alt text](image.png)


```

                    wrap: cell L−1 → cell 0
                        ┌──────────►
                     [L−1] [ 0 ] [ 1 ] [ 2 ]
                  [ · ]               [ ■ ]            ■ = car
               [ · ]                     [ · ]        · = empty cell
              [ ■ ]                       [ ■ ]
              [ · ]   N = 5 cars          [ ■ ]
              [ · ]   L = 16 cells        [ · ]
               [ · ]  ρ = 5/16 ≈ 0.31   [ · ]
                  [ ■ ]               [ · ]
                     [ · ] [ · ] [ · ]

                     ↻ clockwise = forward only
```

- **Density:** `ρ=N/L,` in cars per cell.
- **Flow:** `q=ρvˉ`, where vˉ is the mean speed over all cars.
- How the Cell s move 
### The brake rule v → min(v, g) solves one problem: collisions.

```
Before: [A] [ ] [ ] [B]. Car A, 2 empty cells, then car B.
After A moves 2: [ ] [ ] [A] [B]. A is now directly behind B.
moves 4 cells [A] [ ] [ ] [B] [ ] → A lands in the cell after B
never cant move 3 celss thats not ALLOWED 

```

Questions 

**A car has speed v=2, vmax=5, and gap g=6. With p=0 (no random slowdown), what speed does it move at this step?**

```python
Answer: v = 3

Accelerate: min(2 + 1, 5) = 3
Brake to gap: min(3, 6) = 3. The gap of 6 is bigger, so no braking.
Random slowdown: p = 0, so nothing changes, still 3
Move: 3 cells forward

Is there a minimum distance to keep? No, not as a separate rule. The only limit is v ≤ g, so a car can end up with 0 empty cells in front, right behind the next car.
```

## Condition 

Now take **p = 0** on a nearly empty road. Every car accelerates by 1 each step until it reaches **v_max**. After that, as long as every gap is at least **v_max**, the brake rule never binds. So each car runs at **v_max** forever:

**v̄ = v_max  ⇒  q = v_max.ρ**

This is a straight line through the origin. Flow rises in proportion to the number of cars, because every car moves at full speed.

> **Free-flow branch (p = 0):** if every gap is at least v_max, then v̄ = v_max and q = v_max ρ.

This cannot continue as ρ grows. Cars on the ring have to fit somewhere, so gaps shrink. Count them. The ring has **L** cells and **N** cars, so **L − N** cells are empty. Those empty cells are split among the **N** gaps, so the mean gap is

**ḡ = (L − N) / N    = (1 − ρ) / ρ**

## Lets talk about how to derive the Critial Densisty 

It's basic algebra: solve for ρ.

**Start:** the two flow lines are equal at the peak.
v_max ρ = 1 − ρ

**Step 1:** add ρ to both sides.
v_max ρ + ρ = 1

**Step 2:** take ρ out as a common factor.
ρ (v_max + 1) = 1

**Step 3:** divide both sides by (v_max + 1).

>**ρc = 1 / (v_max + 1)**

Here prhoC means the desisty weere the falow is max if we go above this then we create the congesstion 

# Phantom jam mechanism: 

`Phantom jam mechanism: `a random slowdown shrinks the follower's gap. The brake rule turns that shrunken gap into a slowdown. The slowdown then passes to the next follower, and so on. The disturbance travels backward through the cars, against the direction of travel.

01. Car B brakes at random, so C's gap shrinks from 5 to 4.
02. C must brake to 4, which shrinks D's gap, and the slowdown passes backward.
03. At high density, gaps are tight, so disturbances survive and become jams.


### Question 
- vmax​=5, and every car has v=5 with every gap equal to 8. Car B randomly slows and moves 4 cells, and its follower C moves 5. Next step, with no random slowdown for C, what speed does C move at?

```python
**Answer: v = 5**

**Gap change:** C's gap changes by (what B moved) − (what C moved) = 4 − 5 = −1, so the gap shrinks from 8 to **7**.

**C's update next step:**
1. **Accelerate:** min(5 + 1, 5) = 5
2. **Brake to gap:** min(5, 7) = **5**. The gap is still bigger than 5, so no braking.
3. **Random slowdown:** none for C, still 5
4. **Move:** 5 cells

**Meaning:** at low density, gaps are large. Losing 1 cell (8 → 7) still leaves C enough room for full speed, so the disturbance **dies out** and no jam forms.
```