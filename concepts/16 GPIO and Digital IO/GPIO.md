---
tags: [concept, gpio, group-gpio]
status: seed
aliases: ["general-purpose input/output"]
---
# GPIO

## The idea
A pin software can drive high or low or read.

"General-purpose" means the pin has no fixed job: your code decides, pin by pin, whether it is an
input you read, an output you drive, a pin handed to a peripheral, or an analog pin. On an STM32
each pin is configured through a handful of registers in its [[GPIO Port]]:

| Register | What it sets |
|---|---|
| `MODER` | [[GPIO Mode]]: input, output, alternate function, analog (2 bits per pin) |
| `OTYPER` | [[Push-Pull Output\|push-pull]] or [[Open-Drain Output\|open-drain]] (1 bit) |
| `OSPEEDR` | [[GPIO Output Speed\|output edge speed]] (2 bits) |
| `PUPDR` | internal [[Pull-Up Resistor\|pull-up]] / [[Pull-Down Resistor\|pull-down]] (2 bits) |
| `IDR` / `ODR` | read the pin / the value being driven |
| `BSRR` / `BRR` | [[BSRR Atomic Set and Reset\|set or reset pins in one write]] |
| `LCKR` | [[GPIO Lock\|freeze the configuration]] |
| `AFRL` / `AFRH` | which [[Alternate Function]] (4 bits per pin) |

Before any of these registers respond, the port's clock must be turned on in the RCC (see
[[Peripheral Clock Enable]]).

## Why it matters
GPIO is the first peripheral you meet and the one every other peripheral goes through: a UART,
SPI bus or timer output only reaches the outside world through a pin configured as its alternate
function. Most "my peripheral does nothing" bugs on a new board turn out to be a pin in the wrong
mode, the wrong AF number, or a port clock that was never enabled.

## In our designs
- Module 3 starts here: the LED on PB3 is a GPIO output, and the button on PA12 is a GPIO input with
  an EXTI interrupt.
- On the STM32L412 the GPIO ports sit on the AHB2 bus, starting at `0x48000000` (GPIOA), and their
  clocks are the `GPIOxEN` bits in `RCC_AHB2ENR`.
- Register-level details are in the reference notes ([[STM32L412 GPIOA]]); the driver functions are
  in [[HAL GPIO Driver]] and [[LL GPIO Driver]].

```c
RCC->AHB2ENR |= RCC_AHB2ENR_GPIOBEN;                       // clock on
GPIOB->MODER  = (GPIOB->MODER & ~(3u << (3 * 2))) | (1u << (3 * 2));  // PB3 = output (01)
GPIOB->BSRR   = (1u << 3);                                 // PB3 high: LED on
```

## Related
- [[GPIO Mode]]
- [[STM32L412 GPIOA]]
- [[HAL GPIO Driver]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Name the register you'd change to switch a pin from input to output, and how many bits it uses
  per pin.
- You configure a pin perfectly but reading its registers back shows all zeros. What did you forget?
- Why does a working UART still depend on GPIO configuration?

## My notes


## Sources
- GPIO registers and functional description: RM0394, "General-purpose I/Os (GPIO)" section.
- GPIO base addresses and `RCC_AHB2ENR` bits: `STM32L412.svd` via the reference notes
  ([[GPIOA_MODER]], [[RCC_AHB2ENR]]).
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
