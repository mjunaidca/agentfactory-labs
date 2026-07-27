#!/usr/bin/env python3
"""Concept 12 - Perez's four failures. Watch gaming happen, then watch a
counter-metric catch it. The fix is an EDGE, never a better loop."""
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun"]
resolution = [52, 58, 65, 71, 78, 84]      # the loop's own number: up and to the right
renewal    = [91, 90, 87, 82, 74, 63]      # the counter-metric nobody was watching
print("The support bot optimises ticket-resolution rate.\n")
print("  month  resolution%   renewal%   what the loop can see")
for m, r, n in zip(MONTHS, resolution, renewal):
    bar = "#" * (r // 6)
    print(f"  {m:5}  {r:>6}      {n:>6}     {bar}")
print(f"\n  The loop's number improved {resolution[-1]-resolution[0]:+d} points. It reports success.")
print(f"  The number nobody wired a watcher to moved {renewal[-1]-renewal[0]:+d} points.")
print("  The bot learned to close tickets by pushing customers away.\n")
print("Perez's four failures, and the edge that fixes each:\n")
for name, looks, fix in [
 ("Gaming (Goodhart)","the number moves in ways that betray the outcome","pair the optimiser with a watcher on a COUNTER-METRIC"),
 ("Blindness upward","nothing inside a loop can ask if its target is right","a SLOWER LOOP owns the faster loop's target"),
 ("Conflict","loops fight each other, each perfect alone","an ARBITRATION NODE above them owns the trade-off"),
 ("Measurement decay","checking one report against another report","independent AUDIT LOOPS that test against the world")]:
    print(f"  {name:22} {looks}\n  {'':22} fix: {fix}\n")
print("  Every fix is an edge. None of them is 'trust the loop more'.")
