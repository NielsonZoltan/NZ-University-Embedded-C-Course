---
tags: [concept, components, group-passives]
status: seed
---
# Resistor

## The idea
Limits current or sets a voltage. Specs: resistance, tolerance, power rating.

- **Resistance** comes in standard series (E12, E24, E96). 4.7 kΩ and 10 kΩ exist; 5 kΩ in E12
  doesn't.
- **Tolerance**: 1 % is the norm for SMD now; 5 % is fine for pull-ups, not for a precision
  [[Voltage Divider]].
- **Power rating** depends on the package: roughly 0.1 W for 0603, 0.125 W for 0805, more for
  bigger ones. Check P = I²R against it, with margin.
- SMD codes: "103" = 10 × 10³ = 10 kΩ; "4701" = 470 × 10¹ = 4.7 kΩ.

## Why it matters
Firmware engineers meet resistors constantly: pull-ups and pull-downs that set a default pin
level, current limits for LEDs, dividers on ADC inputs, current-sense shunts in motor drives, and
termination on fast lines. Reading a schematic means knowing which of these each resistor is.

## In our designs
- [[Pull-Up Resistor|Pull-ups]] on a button input or on I2C lines.
- An LED's series resistor ([[Ohm's Law]] sets the current).
- ADC dividers (Module 6). Divider error from 1 % parts can be bigger than the ADC's own error, so
  firmware calibration may be needed.
- On our boards we try to keep to as few distinct resistor values as possible, so the
  pick-and-place machine needs fewer reels.

## Related
- [[Ohm's Law]]
- [[Pull-Up Resistor]]
- [[Current-Limiting Resistor]]
- [[Electronic Components - Index]]

## Check yourself
- What value is an SMD resistor marked "472"?
- A 0603 resistor (0.1 W) drops 5 V. What's the smallest resistance it can be?
- Name three jobs a resistor does on a typical MCU board.

## My notes


## Sources
- E-series values: IEC 60063.
- Package power ratings: typical values from resistor manufacturers' datasheets; check the actual part (general practice, not checked against a specific source).
