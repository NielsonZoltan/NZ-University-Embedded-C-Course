---
tags: [concept, gpio, group-gpio]
status: seed
---
# GPIO Mode

## The idea
Input, output, alternate function or analog, set by the MODER register.

`GPIOx_MODER` has 2 bits per pin (pin *n* uses bits 2n+1:2n):

| MODER | Mode | What drives / reads the pin |
|---|---|---|
| `00` | [[GPIO Input Mode\|Input]] | you read `IDR` |
| `01` | [[GPIO Output Mode\|General-purpose output]] | you write `ODR` / `BSRR` |
| `10` | [[Alternate Function]] | a peripheral (UART, SPI, timer ...) |
| `11` | [[GPIO Analog Mode\|Analog]] | digital path off; ADC/comparator, or just low power |

The other registers refine the mode: `OTYPER` (push-pull or open-drain) and `OSPEEDR` matter for
output and AF, and `PUPDR` adds a pull-up or pull-down in input, output or AF mode.

Changing a 2-bit field safely is a clear-then-set:

```c
GPIOA->MODER = (GPIOA->MODER & ~(3u << (12 * 2)))   // clear PA12's field (11 = analog after reset)
             | (0u << (12 * 2));                     // 00 = input
```

## Why it matters
- Writing a whole value (`GPIOA->MODER = 0x01`) changes **every** pin on the port, including the
  debug pins. Always read-modify-write one field.
- On the STM32L4 most pins reset to analog (`11`), not input. Code written for older STM32 families
  that assumes input (`00`) after reset will misbehave.

## In our designs
- STM32L412 reset values (from the reference notes): `GPIOA_MODER = 0xABFFFFFF` and
  `GPIOB_MODER = 0xFFFFFEBF`. Everything is analog except PA13, PA14, PA15, PB3 and PB4, which reset
  as alternate function because they are the SWD/JTAG debug pins.
- So the LED pin PB3 starts life as a debug (AF) pin until `MX_GPIO_Init()` makes it an output, and
  changing the mode of PA13/PA14 cuts off the SWD debugger.
- In CubeMX the mode is the pin's function in the `.ioc` pinout (GPIO_Output, GPIO_Input,
  GPIO_EXTIx, a peripheral signal, or GPIO_Analog).

## Related
- [[GPIOA_MODER]]
- [[Alternate Function]]
- [[GPIO Analog Mode]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- What MODER value makes pin 5 an output, and what mask clears its field?
- `0xABFFFFFF`: which GPIOA pins are not analog after reset, and in which mode are they?
- Why is `GPIOA->MODER = (1u << 10);` dangerous on a board you debug over SWD?

## My notes


## Sources
- MODER encoding and reset values: RM0394, GPIO registers section ("GPIO port mode register");
  reset values also in [[GPIOA_MODER]] and [[GPIOB_MODER]] (from `STM32L412.svd`).
- Debug pin functions of PA13/PA14/PA15/PB3/PB4: RM0394, debug support section, and the STM32L412xx
  datasheet pin table.
