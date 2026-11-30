---
tags: [concept, electronics, group-laws]
status: seed
---
# Ohm's Law

## The idea
V = I × R.

Voltage (volts) across a resistance (ohms) equals the current (amps) through it times the
resistance. Rearranged: I = V / R, R = V / I. Its partner is power: P = V × I = I² × R = V² / R,
which tells you how hot a part gets.

Handy unit combinations: volts / kΩ = mA, and mA × kΩ = volts.

## Why it matters
Almost every "will this work?" question on a small board is one line of Ohm's law:
- How much current does an LED pin draw?
- How strong is a pull-up, and how much current flows when the line is held low?
- Is this resistor's power rating big enough?

## In our designs
- **LED current limiting.** A 3.3 V GPIO driving a green LED (forward voltage about 2 V) through
  1 kΩ: I = (3.3 − 2.0) / 1000 = 1.3 mA. Well inside an STM32 pin's limit, and visibly lit.
- **I2C pull-up.** 4.7 kΩ to 3.3 V, line held low: I = 3.3 / 4700 ≈ 0.7 mA through the
  [[Open-Drain Output|open-drain]] pin.
- **Pin limits.** The STM32L412 datasheet gives a maximum current per I/O pin and for all pins
  together in Absolute Maximum Ratings; Ohm's law tells you whether your load stays under it.

## Related
- [[Voltage]]
- [[Current]]
- [[Resistance]]
- [[Electronics Fundamentals - Index]]

## Check yourself
- What resistor gives 5 mA through a red LED (Vf ≈ 1.8 V) from 3.3 V?
- How much power does a 10 Ω resistor dissipate with 0.5 A through it? Would a 0603 resistor survive?
- A 10 kΩ pull-up to 3.3 V is held low. How much current flows?

## My notes


## Sources
- Ohm's law and power formulas: general practice, not checked against a source.
- STM32 I/O current limits: STM32L412xx datasheet, Absolute Maximum Ratings (check the current revision on st.com).
