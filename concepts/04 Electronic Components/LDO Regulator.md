---
tags: [concept, components, group-ics-and-modules]
status: seed
---
# LDO Regulator

## The idea
A linear regulator that works with little headroom. Simple and quiet; wastes (Vin - Vout) × I as heat.

A linear regulator is a transistor acting as a variable resistor, adjusted continuously to hold
the output at a set voltage. "Low dropout" means it keeps regulating even when Vin is only a
little above Vout (the dropout voltage, often 0.1-0.5 V at full load).

Its efficiency is roughly Vout / Vin, because the current in equals the current out. The rest is
heat: P = (Vin − Vout) × I.

## Why it matters
- Quiet output with no switching noise, which suits ADC references, sensors and RF.
- Easy to get wrong thermally: 12 V → 3.3 V at 100 mA is 0.87 W of heat, too much for a small
  SOT-23. That's when you use a switching (buck) regulator instead, or first.
- Many LDOs need specific output capacitors (value and ESR range) to be stable.

## In our designs
- The NUCLEO-L412KB makes its 3.3 V with an on-board LDO from the USB 5 V (see UM1956 for the
  part and the current available to your circuits).
- A common pattern: buck converter from the motor/battery supply down to 5 V or so, then an LDO
  to a clean 3.3 V for the MCU and its analog parts.

## Related
- [[Voltage Regulator]]
- [[Dropout Voltage]]
- [[Electronic Components - Index]]

## Check yourself
- An LDO takes 5 V in and gives 3.3 V at 200 mA. How much power does it dissipate, and what's its efficiency?
- Why might a design use a buck converter followed by an LDO?
- What does "dropout voltage" mean, and what happens below it?

## My notes


## Sources
- LDO operation and dissipation: general practice, not checked against a source.
- NUCLEO-32 power supply: UM1956 (STM32 Nucleo-32 boards user manual).
