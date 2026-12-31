---
tags: [concept, stm32, group-chips-and-boards]
status: seed
---
# ST-LINK

## The idea
ST's debug probe, built into Nucleo boards: SWD, flashing and a virtual COM port.

## Why it matters
ST-LINK is the debug probe: it flashes the chip, runs the debugger over SWD and, on Nucleo boards, also gives a USB virtual COM port wired to a UART. You get printf output and debugging over one cable.

## In our designs
- On the NUCLEO-L412KB the ST-LINK is on the same board; CubeIDE and CubeProgrammer use it directly.
- Update its firmware from CubeIDE or CubeProgrammer if the tools ask; mismatched versions cause connection errors.

## Related
- [[Debug Probe]]
- [[Virtual COM Port]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- Name the three things the Nucleo's ST-LINK provides over one USB cable.
- What interface does ST-LINK use to debug the STM32?

## My notes


## Sources
- ST UM1956, *STM32 Nucleo-32 boards user manual*.
- ST UM2237, *STM32CubeProgrammer software description*.

