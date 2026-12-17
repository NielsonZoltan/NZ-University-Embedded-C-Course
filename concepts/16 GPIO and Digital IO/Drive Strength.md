---
tags: [concept, gpio, group-gpio]
status: seed
---
# Drive Strength

## The idea
How much current a pin can source or sink. About 20 mA absolute max per STM32 pin; plan for a few mA.

An output pin is a transistor with some on-resistance, not an ideal voltage source. The more
current you pull from it, the further its voltage sags: a "high" output drops below VDD and a "low"
rises above ground. Datasheets give three kinds of limit:

- **Absolute maximum** current per pin (about ±20 mA on the STM32L4) and a **total** limit for all
  pins of the chip together. Exceeding these can damage the chip.
- **Guaranteed output levels** (`VOH`, `VOL`) at stated test currents. Beyond those currents the
  voltages are not guaranteed.
- Special pins with lower limits (for example pins powered through an internal switch); these are
  listed in the pin table notes.

## Why it matters
- A GPIO is a signal, not a power source. An LED at a few mA is fine; a relay coil, motor, buzzer
  or LED strip needs a [[Transistor]] or [[MOSFET]] driver.
- Running near the absolute maximum, or many pins at once near their limit, heats the chip and
  shifts logic levels enough to cause errors elsewhere.
- Sinking and sourcing are both limited: an LED wired from VDD to the pin (pin sinks) still counts.

## In our designs
- The Nucleo's LD3 on PB3 is driven through a series resistor on the board (UM1956 schematic).
- For anything you add to the course board, design for a few mA per pin and look up the STM32L412xx
  datasheet's absolute maximum ratings (per-pin and total) and I/O static characteristics before
  driving more.

## Related
- [[Absolute Maximum Ratings]]
- [[Current-Limiting Resistor]]
- [[Transistor]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Why does a GPIO's "high" voltage drop as you load it?
- You need to switch a 100 mA relay coil from a GPIO. What do you add?
- Name the two current limits you must check: one per pin and one for the whole chip.

## My notes


## Sources
- Per-pin and total current limits, VOH/VOL test conditions: STM32L412xx datasheet, "Absolute
  maximum ratings" and "I/O port characteristics".
- LD3 drive on the Nucleo: UM1956 (STM32 Nucleo-32 boards user manual), schematics.
- Driver transistors for loads: Horowitz and Hill, *The Art of Electronics* (3rd ed.).
