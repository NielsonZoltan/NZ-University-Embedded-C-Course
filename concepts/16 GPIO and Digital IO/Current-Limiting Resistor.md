---
tags: [concept, gpio, group-gpio]
status: seed
---
# Current-Limiting Resistor

## The idea
A resistor in series with an LED or input to keep current safe.

An [[LED]] has a nearly fixed forward voltage `Vf` once it conducts, so on its own it would draw
whatever current the source can supply. A series resistor sets the current with
[[Ohm's Law]]:

```
R = (Vsupply - Vf) / I
```

Example: a GPIO at 3.3 V, a green LED with `Vf` ≈ 2.0 V (read the LED's datasheet), and 3 mA:
R = (3.3 − 2.0) / 0.003 ≈ 430 Ω. Pick the next standard value up (470 Ω), which gives about 2.8 mA.

## Why it matters
- Without it, the LED and the GPIO both try to carry far more current than either is rated for,
  and the pin's [[Drive Strength]] limit is exceeded.
- Series resistors also protect **inputs**: a resistor of a few hundred ohms to a few kΩ in series
  with a pin that goes off-board limits the current through the pin's protection diodes if the
  outside signal goes above VDD or below ground, and slows down ESD spikes.
- Real GPIO outputs sag under load, so the actual current is a little lower than the formula says.

## In our designs
- The Nucleo's LD3 on PB3 already has its series resistor on the board (see the UM1956 schematic).
- Any LED you add to the course board needs its own resistor; a few mA is plenty for an indicator
  LED and stays well within the STM32L412's per-pin limits.

## Related
- [[LED]]
- [[Ohm's Law]]
- [[Forward Voltage]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Work out the resistor for a red LED (`Vf` ≈ 1.8 V) at 2 mA from 3.3 V.
- Why can't you just connect an LED straight from a GPIO to ground?
- How does a series resistor protect an input pin that connects to the outside world?

## My notes


## Sources
- Ohm's-law sizing and series input protection: Horowitz and Hill, *The Art of Electronics* (3rd ed.);
  general practice.
- STM32 per-pin current limits: STM32L412xx datasheet, "Absolute maximum ratings".
- LD3 circuit: UM1956 (STM32 Nucleo-32 boards user manual), schematics.
