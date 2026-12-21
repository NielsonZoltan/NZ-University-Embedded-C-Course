---
tags: [concept, gpio, group-gpio]
status: seed
---
# GPIO Port

## The idea
A group of up to 16 pins (GPIOA, GPIOB ...) sharing one set of registers.

Each port is one peripheral with its own block of registers (`MODER`, `IDR`, `ODR`, `BSRR` ...).
Within a port, pin *n* owns bit *n* of the 1-bit-per-pin registers (`IDR`, `ODR`, `OTYPER`), bits
2n+1:2n of the 2-bit-per-pin ones (`MODER`, `OSPEEDR`, `PUPDR`), and 4 bits of `AFRL` (pins 0-7)
or `AFRH` (pins 8-15).

In CMSIS each port is a pointer to a `GPIO_TypeDef` struct at the port's base address, so
`GPIOB->ODR` is a register access, not a variable.

## Why it matters
- One register write can change or read **all pins of a port at once**: `GPIOA->IDR` gives all 16
  inputs in one read, and one `BSRR` write can set some pins and clear others in the same bus cycle.
  That's handy for a parallel bus or for sampling several buttons at the same instant.
- Each port has its own clock enable. Forget it and every write to that port is ignored.
- A chip can list more ports than its package has pins: the small packages only bond out some of
  them. The pin table in the datasheet tells you which pins really exist.

## In our designs
- The STM32L412 device file lists ports A, B, C, D and H, `0x400` bytes apart from `0x48000000`
  (GPIOH is at `0x48001C00`). The 32-pin package on the NUCLEO-L412KB brings out only some pins of
  some ports; check UM1956 and the datasheet pin table for the ones you can use.
- The course LED is on port B (PB3) and the button on port A (PA12), so both `GPIOAEN` and `GPIOBEN`
  must be on in `RCC_AHB2ENR`. CubeMX's generated `MX_GPIO_Init()` does this for you.

## Related
- [[GPIO]]
- [[Pin Naming]]
- [[STM32L412 GPIOA]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Which bits of `GPIOx_MODER` belong to pin 9?
- How would you read the level of PA0, PA1 and PA2 at exactly the same instant?
- The datasheet lists GPIOD, but you can't find a PD pin on your board. Why not?

## My notes


## Sources
- Port register map and bit allocation: RM0394, "GPIO registers" section.
- Port base addresses: `STM32L412.svd` via [[GPIOA_MODER]] and the other GPIOx reference notes.
- Board pin availability: UM1956 (STM32 Nucleo-32 boards user manual).
