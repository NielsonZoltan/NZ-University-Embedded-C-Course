---
tags: [concept, gpio, group-gpio]
status: seed
aliases: ["AF"]
---
# Alternate Function

## The idea
Hands a pin to a peripheral (UART TX, SPI SCK, TIM channel). The AF number comes from the datasheet.

Each STM32 pin has a 16-way multiplexer, AF0 to AF15. Two settings pick a peripheral signal:

1. `MODER = 10` (alternate function mode) for that pin.
2. The AF number in `AFRL` (pins 0-7) or `AFRH` (pins 8-15), 4 bits per pin.

Which signal sits behind which AF number is different for every pin and is listed in the
**datasheet's alternate function table** (not the reference manual). The peripheral then drives or
reads the pin; `OTYPER`, `OSPEEDR` and `PUPDR` still apply.

```c
// PA2 as USART2_TX: AF7 on the STM32L4
GPIOA->AFR[0] = (GPIOA->AFR[0] & ~(0xFu << (2 * 4))) | (7u << (2 * 4));  // AFRL, pin 2 = AF7
GPIOA->MODER  = (GPIOA->MODER  & ~(3u   << (2 * 2))) | (2u << (2 * 2));  // MODER = 10
```

(In CMSIS, `AFRL` and `AFRH` are `AFR[0]` and `AFR[1]`.)

## Why it matters
- A peripheral that "does nothing" is often a pin left in GPIO mode, or the right mode with the
  wrong AF number.
- An AF number is per pin, not per peripheral: USART2_TX may be AF7 on one pin and something else,
  or unavailable, on another. Always look it up for the exact pin.
- Selecting the AF doesn't turn the peripheral on: its own clock and enable bits are separate.

## In our designs
- In CubeMX you never type an AF number: picking "USART2_TX" on a pin in the `.ioc` pinout makes
  `HAL_UART_MspInit()` set `MODER` and `AFR` for you (`GPIO_AF7_USART2`). Read that generated
  function once to see it.
- After reset the SWD pins PA13/PA14 are already in AF mode with AF0 (system debug), which is how
  the debugger can connect before your code runs.
- The ST-LINK virtual COM port used in module 3 is USART2 on this board (TX on PA2); the AF number
  for each pin is in the STM32L412xx datasheet's alternate function table.

## Related
- [[GPIOA_AFRL]]
- [[Pin Multiplexing]]
- [[GPIO Mode]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Which register holds the AF number for pin 11, and which bits?
- Where do you find the AF number for SPI1_SCK on PA5: the reference manual or the datasheet?
- You set the AF bits correctly but the UART still sends nothing on the pin. What else must be set?

## My notes


## Sources
- AF multiplexer, MODER and AFRL/AFRH: RM0394, GPIO functional description ("I/O pin alternate
  function multiplexer and mapping") and GPIO registers.
- AF numbers per pin: STM32L412xx datasheet, alternate function tables.
- `GPIO_AF7_USART2` and `HAL_UART_MspInit`: ST STM32L4 HAL (`stm32l4xx_hal_gpio_ex.h`), UM1884.
- Virtual COM port on USART2: UM1956 (STM32 Nucleo-32 boards user manual).
