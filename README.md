# Don't Be Average — Monte Carlo Simulation

A 10,000-run Monte Carlo simulation modeling strategic human behavior in the **"Don't Be Average"** (Guess 2/3 of the Average) game theory problem, including the top-2% bonus and the `100`-submission void exception.

## Methodology
Models bounded rationality using a mixed population (`N = 1,000` per run):
* **25% Level-0:** Uniform random guesses in `[0, 100]`
* **35% Level-1:** Best response to Level-0 (`~33.3`)
* **20% Level-2:** Best response to Level-1 (`~22.2`)
* **10% Level-3+ / Nash Seekers:** Low guesses near `[0, 15]`
* **10% Top-2% Gamblers:** High guesses near `99.99` aiming for the top-2% bonus while avoiding the `100` void threshold

## Results
Across 10,000 simulations, the target `T = (2/3) * A` converges to a mode of **`26.1`** (mean `~26.24`), making **`26.1`** the optimal submission under these behavioral assumptions.

## Run It Yourself
```bash
python3 dont_be_average_sim.py
```
