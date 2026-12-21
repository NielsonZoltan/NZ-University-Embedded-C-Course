---
tags: [concept, gpio, group-gpio]
status: seed
---
# GPIO Input Mode

## The idea
The pin is read through the input data register (IDR).

With `MODER = 00` the output buffer is off and the pin goes through a [[Schmitt Trigger]] into
`GPIOx_IDR`, where the hardware samples it every AHB clock cycle. Bit *n* of `IDR` is the logic level
on pin *n*. The optional internal pull-up or pull-down (`PUPDR`) gives the pin a default level when
nothing drives it; without one it is a [[Floating Input]].

```c
if ((GPIOA->IDR & (1u << 12)) == 0) { /* PA12 is low */ }
// HAL: HAL_GPIO_ReadPin(GPIOA, GPIO_PIN_12) == GPIO_PIN_RESET
```

## Why it matters
- An input with no driver and no pull reads garbage and can waste power. Every input needs a
  defined level: an external driver, an external resistor, or the internal pull.
- The Schmitt trigger gives the input hysteresis, so a slowly changing signal produces one clean
  transition instead of a burst. It does not remove switch bounce, which lasts milliseconds (see
  [[Debouncing]]).
- `IDR` is read-only and reflects the pin *now*. A change that comes and goes between two reads is
  missed; to catch short events use an interrupt ([[EXTI]]) or a timer input capture.

## In our designs
- Module 3's button on PA12 is an input with the internal **pull-up**: released, the pull-up reads
  1; pressed, the button shorts the pin to ground and it reads 0 (active low). That is why the
  module asks for a **falling-edge** trigger: the press is the high-to-low transition.
- The internal pull-up on the STM32L4 is around 40 kΩ (datasheet value, typical), fine for a button
  on a short wire.

## Related
- [[GPIOA_IDR]]
- [[Floating Input]]
- [[Pull-Up Resistor]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Write the expression that is true when PB0 is high.
- Your button input reads 0 and 1 at random even when nobody touches it. Name two possible fixes.
- Why does module 3 pair a pull-up with a falling-edge trigger?

## My notes


## Sources
- Input configuration, Schmitt trigger and IDR sampling: RM0394, GPIO functional description
  ("Input configuration").
- Internal pull-up value: STM32L412xx datasheet, I/O port characteristics (R_PU).
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
