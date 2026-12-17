---
tags: [concept, gpio, group-gpio]
status: seed
---
# Pin Multiplexing

## The idea
Each pin can serve several functions; you choose one, which is why pin planning matters.

A microcontroller has far more peripheral signals than pins, so each pin connects to several
possible functions through a multiplexer: plain GPIO, a handful of
[[Alternate Function|alternate functions]] (UART, SPI, I2C, timer channels ...), and analog inputs.
Only one can own the pin at a time. Most signals are also offered on more than one pin, so there
are usually several ways to route a design.

## Why it matters
- **Conflicts are real.** If SPI1's only free SCK pin is also the pin you need for an ADC channel,
  one of them has to move. Finding that out after the PCB is made means a board respin or bodge
  wires.
- **Pin planning is a design step.** Before drawing a schematic, list every signal you need and
  assign pins with a tool (STM32CubeMX shows conflicts in red), leaving the debug pins (SWD) free.
- Some functions have fixed pins (crystal pins, BOOT0, SWD) and some peripherals' options are
  limited; place those first, then fit the flexible signals around them.

## In our designs
- On the NUCLEO-L412KB many pins are already committed by the board: the ST-LINK uses the SWD pins
  and the virtual COM port, and the LED sits on PB3. UM1956 lists what each Arduino-style header pin
  is wired to, including pins joined by solder bridges.
- Use the course's `.ioc` file in STM32CubeMX as the pin plan: assign the peripheral signal on the
  pin, and CubeMX generates the matching AF setup.

## Related
- [[Alternate Function]]
- [[Pinout]]
- [[STM32CubeMX]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Why can't one pin be a UART TX and an ADC input at the same time?
- Give two reasons to plan pins in CubeMX before drawing the schematic.
- Which pins would you reserve first on a new STM32 design, and why?

## My notes


## Sources
- Pin multiplexer: RM0394, GPIO functional description ("I/O pin alternate function multiplexer
  and mapping"); per-pin options: STM32L412xx datasheet, pinout and alternate function tables.
- Board wiring and solder bridges: UM1956 (STM32 Nucleo-32 boards user manual).
- Pin planning advice: general practice, not checked against a source.
