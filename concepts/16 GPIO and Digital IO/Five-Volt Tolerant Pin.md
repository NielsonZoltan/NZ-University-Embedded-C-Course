---
tags: [concept, gpio, group-gpio]
status: seed
aliases: ["FT"]
---
# Five-Volt Tolerant Pin

## The idea
A pin that can take 5 V inputs even though the chip runs at 3.3 V (only while configured as input/AF).

Normal pins have protection diodes to VDD, so a voltage above VDD forces current into the supply.
Five-volt tolerant pins, marked **FT** (with suffixes like `FT_a`, `FT_f`) in the datasheet pin table,
use a different protection structure that lets the pin sit above VDD. Conditions:

- The chip must be **powered**: the absolute maximum for FT pins is a limit relative to the supply
  (roughly VDD + 4 V, capped at 5.5 V on the STM32L4; read the exact formula in the datasheet). With
  VDD at 0 V, 5 V on the pin is out of spec.
- Not in **analog mode**: an FT pin used as an analog input is not 5 V tolerant.
- The internal **pull-up must be off**, or it connects the 5 V line to VDD through about 40 kΩ.
- An FT pin can't **drive** 5 V. Push-pull output goes only to VDD; to signal a 5 V input, use
  open-drain with an external pull-up to 5 V.

## Why it matters
It lets a 3.3 V microcontroller read a 5 V sensor or logic output directly, or share a 5 V
open-drain bus, without a [[Level Shifter]]. Using a non-FT pin (marked `TT` or plain I/O) the same
way slowly damages it or back-powers the 3.3 V rail.

## In our designs
- Check the I/O structure column of the STM32L412xx datasheet pin table for the exact pin before
  connecting anything 5 V to the course board; don't assume all pins are FT.
- A 5 V device on the Nucleo: input to an FT pin (pull-up off) is fine; output from the MCU into a
  5 V input either reads correctly at 3.3 V (check the device's `VIH`) or needs open-drain plus an
  external pull-up to 5 V on an FT pin, or a level shifter.

## Related
- [[Level Shifter]]
- [[Open-Drain Output]]
- [[Absolute Maximum Ratings]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Why is 5 V on an FT pin out of spec when the MCU is unpowered?
- Why must the internal pull-up be off when an FT pin sees 5 V?
- How do you send a 5 V logic high from a 3.3 V MCU without a level-shifter chip?

## My notes


## Sources
- FT pin designation and I/O structures: STM32L412xx datasheet, pin description table and its
  legend; voltage limit on FT pins: "Absolute maximum ratings" (voltage characteristics).
- 5 V tolerance and analog mode: RM0394, GPIO functional description, and the datasheet notes on
  `FT_a` pins.
- Open-drain to a higher voltage: ST AN4899 (STM32 GPIO configuration for hardware settings and
  low-power consumption).
