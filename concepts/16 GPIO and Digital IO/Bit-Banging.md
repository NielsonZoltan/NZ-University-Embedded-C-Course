---
tags: [concept, gpio, group-inputs]
status: seed
---
# Bit-Banging

## The idea
Implementing a protocol by toggling GPIOs in software instead of using a peripheral.

The CPU does the peripheral's job: it sets and clears output pins and samples input pins in the
right order and with the right delays to produce a serial protocol (SPI, I2C, UART, 1-Wire, a
WS2812 LED stream, a custom sensor interface).

## Why it matters
- **When it helps**: no hardware peripheral left, the peripheral is on the wrong pins, an unusual
  protocol no peripheral supports, or a quick bring-up test.
- **What it costs**:
  - CPU time: the core is busy for the whole transfer.
  - Timing jitter: an interrupt arriving mid-transfer stretches a bit. Protocols with a shared clock
    line (SPI, I2C) tolerate that; protocols that depend on exact timing (UART, WS2812) may not,
    unless you disable interrupts during the transfer and accept the added
    [[Interrupt Latency]] elsewhere.
  - Speed: the bit rate is limited by how fast the code can toggle pins, which also depends on
    compiler optimisation level.
- Use [[BSRR Atomic Set and Reset|BSRR]] writes to change pins, so the bit-banging code and any
  interrupt handlers on the same port don't corrupt each other.

## In our designs
- The course uses the hardware UART, SPI and I2C peripherals (modules 3 and 5). Bit-banging is worth
  doing once as an exercise, for example a [[Software SPI]] master, then comparing it with the
  hardware SPI on a logic analyser.

## Related
- [[Software SPI]]
- [[Jitter]]
- [[BSRR Atomic Set and Reset]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Name two situations where bit-banging is a reasonable choice.
- Why does bit-banged SPI tolerate an interrupt mid-byte better than bit-banged UART?
- Why should bit-banging code use BSRR rather than `ODR |=`?

## My notes


## Sources
- Bit-banging trade-offs: general practice, not checked against a source.
- BSRR: RM0394, GPIO registers.
- Module 5: [05_spi_i2c/README.md](../../05_spi_i2c/README.md)
