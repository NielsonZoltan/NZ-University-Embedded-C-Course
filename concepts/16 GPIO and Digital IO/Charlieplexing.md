---
tags: [concept, gpio, group-inputs]
status: seed
---
# Charlieplexing

## The idea
Driving many LEDs from few pins using tri-state outputs.

Every GPIO has three useful states: driven high, driven low, and [[Tri-State|high impedance]]
(input). Connect a pair of LEDs, in opposite directions, between every pair of pins. To light one
LED, drive its anode pin high, its cathode pin low, and set every other pin to input so no other
LED sees a voltage. With *n* pins you can address *n*(*n* − 1) LEDs: 3 pins → 6 LEDs, 4 → 12,
5 → 20.

Only one LED (or a carefully chosen set) can be on at once, so a display is refreshed by cycling
through the LEDs fast enough that the eye sees them all lit (above roughly 100 Hz for the whole
cycle).

## Why it matters
- Huge pin savings compared with one pin per LED, and more LEDs per pin than a row/column matrix.
- Costs: each LED is lit only 1/N of the time, so the display is dimmer and needs higher peak
  current; one failed LED (shorted or open) can make other LEDs light wrongly; and the firmware must
  never leave two pins driven when it shouldn't, or LEDs light that shouldn't.
- Current-limiting resistors usually go on each pin; the current then flows through two of them.

## In our designs
- Not part of the course modules. It's a good GPIO exercise on the NUCLEO-L412KB: 3 pins and
  6 LEDs, switching each pin between output (`MODER = 01`) and input (`MODER = 00`, no pull) from a
  timer interrupt.

## Related
- [[Tri-State]]
- [[LED]]
- [[Current-Limiting Resistor]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- How many LEDs can 6 pins charlieplex?
- Why must every unused pin be an input, not driven low, when lighting one LED?
- Why does a charlieplexed display look dimmer than directly driven LEDs at the same current?

## My notes


## Sources
- Technique and n(n − 1) count: Maxim Integrated application note 1880, "Charlieplexing - Reduced
  Pin-Count LED Display Multiplexing".
- Tri-state GPIO configuration: RM0394, GPIO functional description.
