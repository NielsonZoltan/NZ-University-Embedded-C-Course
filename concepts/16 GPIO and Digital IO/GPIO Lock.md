---
tags: [concept, gpio, group-gpio]
status: seed
---
# GPIO Lock

## The idea
The LCKR register can freeze a pin's configuration until the next reset.

Locking a pin freezes its configuration registers: `MODER`, `OTYPER`, `OSPEEDR`, `PUPDR` and its
`AFRL`/`AFRH` field. It does **not** freeze the output value: `ODR` and `BSRR` still work, so a
locked output can still be driven high and low. The lock holds until the next MCU reset (or a reset
of the GPIO peripheral).

To stop it happening by accident, the lock takes a key sequence on `GPIOx_LCKR`, using 32-bit
writes, with the same pin mask in bits 15:0 every time:

```c
uint32_t pins = (1u << 3);                 // lock PB3
GPIOB->LCKR = GPIO_LCKR_LCKK | pins;       // write LCKK=1
GPIOB->LCKR = pins;                        // write LCKK=0
GPIOB->LCKR = GPIO_LCKR_LCKK | pins;       // write LCKK=1
(void)GPIOB->LCKR;                         // read
if (GPIOB->LCKR & GPIO_LCKR_LCKK) { /* lock is active */ }
```

## Why it matters
In safety-related or long-running products it protects critical pins (a motor driver enable, a
safety output, a communication pin) from being reconfigured by a firmware bug or a stray pointer.
The flip side: a locked pin can't be reconfigured, even for low-power modes, until reset.

## In our designs
- Not used in the course modules so far. `HAL_GPIO_LockPin()` and `LL_GPIO_LockPin()` run the key
  sequence for you (see [[HAL_GPIO_LockPin]]).
- The STM32L412 `GPIOx_LCKR` has `LCK0`..`LCK15` in bits 15:0 and the key bit `LCKK` in bit 16
  ([[GPIOA_LCKR]]).

## Related
- [[GPIOA_LCKR]]
- [[HAL_GPIO_LockPin]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- After locking PB3, can you still toggle it? Can you switch it to input?
- Why does the lock need a three-write sequence instead of one write?
- What undoes a GPIO lock?

## My notes


## Sources
- Lock mechanism, key sequence and locked registers: RM0394, GPIO functional description ("I/O
  locking mechanism") and GPIO registers ("GPIO port configuration lock register").
- LCKR fields: [[GPIOA_LCKR]] (from `STM32L412.svd`); HAL function: `stm32l4xx_hal_gpio.c`, UM1884.
