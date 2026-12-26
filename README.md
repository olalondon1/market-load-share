# Market Load Share

A cooperative collects produce along a route. A lot picked up at the second stop should only share the legs it travels. This offline tool splits each leg by cargo weight and makes the final whole-naira amounts add up to the agreed fare.

## Run it

Use Python 3.10+ with no additional packages. From the project directory run

    python3 app.py example.csv
    python3 -m unittest -v

In the synthetic example, A and B split NGN 3,000 in a 1 to 2 ratio. C joins at the hub. All three split NGN 5,000 for the last leg. A owes 2,111, B owes 4,222 and C owes 1,667. The result totals exactly NGN 8,000.

## Write the manifest

Keep the header in example.csv. Use a distinct leg ID for each journey segment, even on return trips. Repeat that segment's **full fare** for every lot aboard. The tool counts the fare once per segment. Use anonymous lot IDs and whole kilograms. Each lot appears at most once per leg.

The calculation keeps exact fractions through the trip, rounds each lot down, then distributes the outstanding naira to the largest fractional remainders. Equal remainders use ascending case-sensitive lot ID. Agree on this rule before dispatch.

The tool assumes all loads have been entered. It cannot infer missing legs, price freight, account for bulky packages or handle an empty return journey. It records no payments.

Part of the 31-day project series · Day 5 · 26 December 2026.
