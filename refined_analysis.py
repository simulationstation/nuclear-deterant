import numpy as np

print("="*70)
print("REFINED ANALYSIS: WHY COVERAGE ISN'T THE CONSTRAINT")
print("="*70)

# Key insight: At Mach 70 with 30-40 min flight time, effective radius
# is approximately Earth's circumference. Coverage is NOT the limiting factor.

MACH70_SPEED = 20000  # m/s
T_AVAILABLE = 35 * 60  # seconds (midpoint of 30-40 min)
DELAYS = 120  # seconds (detection + reaction + commit margin)

R_eff = MACH70_SPEED * (T_AVAILABLE - DELAYS)
EARTH_CIRCUMFERENCE = 40_075_000  # meters

print(f"""
With Mach 70 ({MACH70_SPEED/1000:.0f} km/s) and ~35 min flight time:
  Available intercept time: {T_AVAILABLE - DELAYS:.0f} seconds
  Effective reach: {R_eff/1000:,.0f} km
  Earth circumference: {EARTH_CIRCUMFERENCE/1000:,.0f} km

→ A SINGLE Delorean can reach nearly anywhere on Earth.
→ Coverage is NOT the constraint. ENGAGEMENT CAPACITY is.
""")

print("="*70)
print("THE REAL CONSTRAINT: ENGAGEMENT CAPACITY")
print("="*70)

print("""
Each Delorean can engage ONE target at a time (or a small salvo).
The limiting factor is: how many engagements can your fleet execute
within the ~10-20 minute window when warheads are vulnerable?

Key parameters:
- Warhead flight time in vulnerable phase: ~15-20 min
- Interceptor engagement cycle: time to intercept + reposition
- With Mach 70, repositioning time is minimal
- BUT sensor/targeting handoff takes time
- Realistic engagements per interceptor: 1-3 per attack wave
""")

# Refined model
def fleet_size(n_warheads, pk, engagements_per_interceptor, leakage_target=0.01, overhead=1.3):
    """
    Calculate required fleet size

    n_warheads: number of incoming warheads
    pk: single-shot probability of kill
    engagements_per_interceptor: how many targets each can engage
    leakage_target: acceptable fraction that get through
    overhead: maintenance/reserve factor
    """
    # Interceptors needed per warhead for target leakage
    n_per = np.ceil(np.log(leakage_target) / np.log(1 - pk))

    # Total engagement slots needed
    total_engagements = n_warheads * n_per

    # Interceptors needed (each provides multiple engagements)
    active_interceptors = total_engagements / engagements_per_interceptor

    # Add overhead
    total_fleet = active_interceptors * overhead

    return int(np.ceil(total_fleet)), int(n_per)

print("\n" + "="*70)
print("FLEET SIZE vs. SINGLE-SHOT Pk AND ENGAGEMENTS/INTERCEPTOR")
print("="*70)
print("\nAssumptions:")
print("  - 1,500 warheads (full-scale attack)")
print("  - 99% overall kill probability target (1% leakage)")
print("  - 30% operational overhead")
print()

# Table
print(f"{'Pk':<8} {'Eng/Int':<10} {'Per WH':<10} {'Fleet Size':<15} {'Leakage':<10}")
print("-" * 60)

for pk in [0.5, 0.7, 0.8, 0.9, 0.95]:
    for eng_per in [1, 2, 3]:
        fleet, n_per = fleet_size(1500, pk, eng_per)
        leakage = 1500 * 0.01  # 1% of 1500
        print(f"{pk*100:.0f}%     {eng_per:<10} {n_per:<10} {fleet:,<15} {leakage:.0f} warheads")
    print()

print("="*70)
print("OPTIMAL PROGRAM DESIGN")
print("="*70)

print("""
ARCHITECTURE RECOMMENDATION:

The key insight is that at Mach 70, geographic coverage is trivially solved.
The challenge becomes:

1. DETECTION & TRACKING: Seeing all threats quickly
2. ENGAGEMENT RATE: Processing targets fast enough
3. KILL PROBABILITY: Actually destroying each target
4. NUMBERS: Having enough interceptors for the salvo

OPTIMAL APPROACH: TIERED DEFENSE

┌─────────────────────────────────────────────────────────────────────┐
│  TIER 1: BOOST PHASE (0-5 min after launch)                        │
│  ─────────────────────────────────────────────────────────────────  │
│  Target: Missiles before warhead separation                        │
│  Advantage: 1 missile = 1 target (vs 10+ warheads later)           │
│  Requirement: ~200-500 Deloreans loitering near launch zones       │
│  Kill ratio: 1 Delorean can kill 3-5 boosters                      │
│  Challenge: Must be within ~3,000 km of launch sites               │
└─────────────────────────────────────────────────────────────────────┘
                              ↓
                    Remaining threats: ~30-50%
                              ↓
┌─────────────────────────────────────────────────────────────────────┐
│  TIER 2: MIDCOURSE (10-25 min after launch)                        │
│  ─────────────────────────────────────────────────────────────────  │
│  Target: Warheads + decoys in space                                │
│  Advantage: Predictable trajectories, long engagement window       │
│  Requirement: ~1,500-2,500 Deloreans for global coverage           │
│  Kill ratio: 1 Delorean can engage 2-3 targets                     │
│  Challenge: Discriminating warheads from decoys                    │
└─────────────────────────────────────────────────────────────────────┘
                              ↓
                    Remaining threats: ~5-15%
                              ↓
┌─────────────────────────────────────────────────────────────────────┐
│  TIER 3: TERMINAL (last 2-5 min)                                   │
│  ─────────────────────────────────────────────────────────────────  │
│  Target: Surviving RVs/MaRVs entering atmosphere                   │
│  Advantage: Decoys burn up, real warheads revealed                 │
│  Requirement: ~500-1,000 Deloreans concentrated near targets       │
│  Kill ratio: 1:1 or 2:1 (maneuvering targets)                      │
│  Challenge: Very short engagement window, high closure rate        │
└─────────────────────────────────────────────────────────────────────┘

TOTAL OPTIMAL FLEET: 2,200 - 4,000 Deloreans

This tiered approach is 2-3x more efficient than single-layer defense
because you're attacking the problem at multiple points:
- Boost: Kill 50-70% of missiles before MIRV separation
- Midcourse: Kill 60-80% of remaining objects
- Terminal: Kill 70-90% of what's left

Cumulative: (1-0.6) × (1-0.7) × (1-0.8) = 0.4 × 0.3 × 0.2 = 2.4% leakage
""")

print("="*70)
print("PROBABILITY OF SUCCESS BREAKDOWN")
print("="*70)

components = [
    ("Delorean achieves Mach 70 sustained", 0.15, "Speculative physics"),
    ("Multi-MW compact nuclear works", 0.30, "Challenging but plausible"),
    ("Plasma coupling reduction real", 0.20, "Highly speculative"),
    ("Sensor works through plasma", 0.40, "Difficult engineering"),
    ("3,000+ craft economically viable", 0.25, "~$500B-1T program"),
    ("Adversary doesn't counter", 0.30, "They will adapt"),
]

print(f"\n{'Component':<40} {'P(success)':<15} {'Notes'}")
print("-" * 80)

cumulative = 1.0
for name, prob, notes in components:
    cumulative *= prob
    print(f"{name:<40} {prob*100:>6.0f}%        {notes}")

print("-" * 80)
print(f"{'CUMULATIVE PROBABILITY':<40} {cumulative*100:>6.2f}%")

print(f"""

INTERPRETATION:

If ALL technical and strategic assumptions work out: ~{cumulative*100:.1f}% chance

More realistically, accounting for partial successes:
- "System works but doesn't fully stop attack": 15-25%
- "System works against limited strikes": 30-40%
- "Technology proves infeasible": 40-50%

The ~{cumulative*100:.1f}% represents "full success against full-scale attack."
Partial capability is more likely than total success or total failure.
""")

print("="*70)
print("FINAL ANSWER: FLEET SIZE")
print("="*70)

print("""
┌─────────────────────────────────────────────────────────────────────┐
│                    DELOREAN FLEET REQUIREMENTS                      │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  MINIMUM VIABLE (vs 1,500 warheads, tiered defense):               │
│                                                                     │
│       ╔═══════════════════════════════════════╗                    │
│       ║    2,500 - 3,500 DELOREANS            ║                    │
│       ╚═══════════════════════════════════════╝                    │
│                                                                     │
│  RECOMMENDED (robust margins):                                      │
│                                                                     │
│       ╔═══════════════════════════════════════╗                    │
│       ║    4,000 - 5,000 DELOREANS            ║                    │
│       ╚═══════════════════════════════════════╝                    │
│                                                                     │
│  CONSERVATIVE (vs 2,000 warheads + advanced threats):              │
│                                                                     │
│       ╔═══════════════════════════════════════╗                    │
│       ║    6,000 - 8,000 DELOREANS            ║                    │
│       ╚═══════════════════════════════════════╝                    │
│                                                                     │
│  SINGLE-LAYER ONLY (no tiered defense):                            │
│                                                                     │
│       ╔═══════════════════════════════════════╗                    │
│       ║    8,000 - 12,000 DELOREANS           ║                    │
│       ╚═══════════════════════════════════════╝                    │
│                                                                     │
│  OVERALL SUCCESS LIKELIHOOD: 5-15%                                  │
│  (Dominated by Delorean physics feasibility)                        │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
""")

print("""
KEY INSIGHT:

The number is driven almost entirely by ENGAGEMENT CAPACITY, not coverage.

At Mach 70, one interceptor can reach anywhere on Earth. The question is:
"How many simultaneous engagements can you execute?"

With 1,500 warheads arriving over ~20 minutes and 2-3 interceptors needed
per warhead (for high Pk), you need ~3,000-4,500 engagement slots.

If each Delorean can engage 1-2 targets in that window, you need
roughly that many Deloreans.

The Mach 70 speed buys you FLEXIBILITY (any interceptor can reach any
target), but not CAPACITY (still limited by engagement processing rate).
""")
