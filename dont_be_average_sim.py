#!/usr/bin/env python3
"""
Monte Carlo Simulation for the 'Don't Be Average' Game Theory Problem.
Models bounded rationality (Level-k reasoning) and edge-case rules across 10,000 runs.
"""

import random
import statistics
from collections import Counter

# Simulation Parameters
APPLICANTS_PER_RUN = 1000
TOTAL_RUNS = 10000

def generate_population(n: int) -> list[float]:
    """
    Simulates N applicants submitting real numbers in:
    - 25% Level-0: Uniform random guesses [0, 100]
    - 35% Level-1: Best response to Level-0 (~33.3)
    - 20% Level-2: Best response to Level-1 (~22.2)
    - 10% Level-3+ / Nash Seekers: Low numbers near [0, 15]
    - 10% Top-2% Gamblers: High numbers near 99.99 avoiding the 100-void rule
    """
    submissions = []
    for _ in range(n):
        archetype = random.random()
        if archetype < 0.25:
            val = random.uniform(0, 100)
        elif archetype < 0.60:
            val = random.gauss(33.33, 5.0)
        elif archetype < 0.80:
            val = random.gauss(22.22, 4.0)
        elif archetype < 0.90:
            val = random.gauss(8.0, 5.0)
        else:
            if random.random() < 0.15:
                val = 100.0
            else:
                val = random.uniform(98.5, 99.999)
        
        submissions.append(max(0.0, min(100.0, val)))
    return submissions

def run_simulation():
    targets = []
    averages = []
    top_2_void_count = 0
    
    candidates = [0.0, 10.0, 15.0, 18.0, 20.0, 22.0, 25.0, 26.1, 33.3, 99.99, 100.0]
    wins = {c: 0 for c in candidates}

    for _ in range(TOTAL_RUNS):
        pop = generate_population(APPLICANTS_PER_RUN)
        
        # Exception rule: if > 2% submit exact 100, top-2% bonus is voided
        exact_100s = sum(1 for x in pop if x == 100.0)
        top_2_active = exact_100s <= (0.02 * APPLICANTS_PER_RUN)
        if not top_2_active:
            top_2_void_count += 1

        avg = sum(pop) / APPLICANTS_PER_RUN
        target = (2 / 3) * avg
        
        averages.append(avg)
        targets.append(target)

        # Closest 25% cutoff and Top 2% cutoff
        distances = sorted(abs(x - target) for x in pop)
        closest_25_cutoff = distances[int(0.25 * APPLICANTS_PER_RUN) - 1]
        
        sorted_pop = sorted(pop, reverse=True)
        top_2_cutoff = sorted_pop[int(0.02 * APPLICANTS_PER_RUN) - 1]

        for c in candidates:
            won_closest = abs(c - target) <= closest_25_cutoff
            won_top_2 = top_2_active and (c >= top_2_cutoff)
            if won_closest or won_top_2:
                wins[c] += 1

    # Calculate Modes (1 decimal place and 2 decimal places)
    mode_1dp, count_1dp = Counter(round(t, 1) for t in targets).most_common(1)[0]
    mode_2dp, count_2dp = Counter(round(t, 2) for t in targets).most_common(1)[0]

    print("=" * 62)
    print(f"MONTE CARLO RESULTS ({TOTAL_RUNS:,} runs, N={APPLICANTS_PER_RUN:,})")
    print("=" * 62)
    print(f"Mean Target (T = 2/3 * A):         {statistics.mean(targets):.4f}")
    print(f"Median Target:                     {statistics.median(targets):.4f}")
    print(f"Mode Target (1 decimal place):     {mode_1dp:.1f} (appeared {count_1dp:,} times)")
    print(f"Mode Target (2 decimal places):    {mode_2dp:.2f} (appeared {count_2dp:,} times)")
    print(f"Top-2% Bonus Voided Rate:          {(top_2_void_count / TOTAL_RUNS) * 100:.2f}%")
    print("-" * 62)
    print("CANDIDATE SUBMISSION WIN RATES (Bonus Earned %):")
    for c in candidates:
        win_pct = (wins[c] / TOTAL_RUNS) * 100
        bar = "█" * int(win_pct // 2)
        print(f"  Submit {c:6.2f} -> {win_pct:6.2f}%  {bar}")
    print("=" * 62)

if __name__ == "__main__":
    run_simulation()
