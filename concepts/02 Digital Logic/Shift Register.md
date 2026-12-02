---
tags: [concept, logic, group-sequential-logic]
status: seed
---
# Shift Register

## The idea
Flip-flops chained so the data moves one place per clock. Turns serial data into parallel and back; the core of SPI and UART.

Picture 8 [[Flip-Flop|flip-flops]] in a row, each one's output feeding the next one's input. On
each clock edge every bit moves one place along. Feed one bit in per clock at one end, and after 8
clocks a whole byte is sitting in the row, readable all at once (serial in, parallel out). Load a
byte all at once and clock it out one bit at a time (parallel in, serial out).

## Why it matters
- Every serial peripheral is built around one. When you write a byte to the SPI or UART data
  register, hardware loads it into a shift register and clocks it out bit by bit while your code
  does something else. When a byte has been shifted in, a flag (RXNE) tells you it's ready.
- Shift-register chips (74HC595 out, 74HC165 in) are a cheap way to get more outputs or inputs
  from three MCU pins.
- In C, `x << 1` and `x >> 1` do the same thing to a variable in one step.

## In our designs
- [[SPI]] on the STM32L412 is literally two shift registers, one in the master and one in the
  slave, joined into a ring by MOSI and MISO: every clock, one bit leaves each side and one
  arrives. That's why SPI always receives while it sends (Module 5 loopback task).
- [[UART]] uses a shift register plus start/stop bits to frame each byte.

## Related
- [[SPI]]
- [[Serial vs Parallel]]
- [[Digital Logic - Index]]

## Check yourself
- How many clock edges does it take to shift a full byte out of an 8-bit shift register?
- Why does `HAL_SPI_TransmitReceive()` make sense, but a "receive only" SPI still has to send something?
- Sketch how a 74HC595 could drive 8 LEDs from 3 GPIO pins.

## My notes


## Sources
- SPI as a pair of shift registers: RM0394, SPI functional description.
- Shift register basics: general practice, not checked against a source.
- Module 5: [05_spi_i2c/README.md](../../05_spi_i2c/README.md)
