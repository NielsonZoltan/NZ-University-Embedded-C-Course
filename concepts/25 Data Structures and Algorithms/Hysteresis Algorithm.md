---
tags: [concept, algorithms, group-algorithms]
status: seed
---
# Hysteresis Algorithm

## The idea
Using different thresholds for turning on and off.

## Why it matters
With a single threshold, a noisy signal near it switches on and off rapidly (chatter). Using a higher threshold to turn on and a lower one to turn off gives a dead band that the noise can't cross.

## In our designs
- Over-temperature shutdown: off above 85 °C, back on only below 75 °C. Battery-low warning: set at 3.3 V, clear at 3.5 V.
- Pick the band wider than the noise you measure on the real signal.

## Related
- [[Hysteresis]]
- [[Data Structures and Algorithms - Index]]

## Check yourself
- Why does a fan controlled by one threshold chatter?
- A sensor has ±0.5 °C noise. What is the minimum useful hysteresis band?

## My notes


## Sources
- Same idea in hardware: Schmitt trigger input. Horowitz and Hill, *The Art of Electronics*, 3rd ed., 4.3.2 (comparators with hysteresis) (section number from memory, not checked).
