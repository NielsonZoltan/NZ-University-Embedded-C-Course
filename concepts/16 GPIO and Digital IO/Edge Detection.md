---
tags: [concept, gpio, group-external-interrupts]
status: seed
---
# Edge Detection

## The idea
Triggering on rising, falling or both edges of a signal.

An edge detector reacts to a **change** of level, not to the level itself: a
[[Rising Edge|rising edge]] (0 → 1), a [[Falling Edge|falling edge]] (1 → 0), or both. In the STM32
[[EXTI]] each GPIO line has a bit in `RTSR1` (rising) and `FTSR1` (falling); set one, the other, or
both.

Pick the edge from the circuit:

| Circuit | Event | Edge |
|---|---|---|
| Button to GND with pull-up (active low) | press | falling |
| Button to VDD with pull-down (active high) | press | rising |
| Either | press **and** release | both |

## Why it matters
- With both edges enabled the interrupt doesn't tell you which edge happened. Read the pin (`IDR`) in
  the handler to find the new level, and remember that by then it may already have changed again.
- Edges catch short pulses that polling would miss, but they also catch every switch bounce and
  noise spike: a button needs [[Debouncing]] whichever edge you choose.
- To measure *when* an edge happened precisely, a timer's [[Input Capture]] latches the time in
  hardware; an EXTI handler reading a timer adds the interrupt latency.

## In our designs
- Module 3 task 2: the button on PA12 has a pull-up and goes to ground, so a press is a **falling**
  edge (`GPIO_MODE_IT_FALLING` in HAL, set as the pin's GPIO mode in CubeMX).
- Module 4 task 2 reads TIM2 from the EXTI callback to timestamp presses, the software version of
  input capture.

## Related
- [[EXTI]]
- [[Rising Edge]]
- [[Falling Edge]]
- [[Input Capture]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- A button is wired to 3.3 V with a pull-down. Which edge marks the press?
- With both edges enabled, how does your handler know whether the button was pressed or released?
- Why does a timer input capture timestamp an edge more precisely than an EXTI handler?

## My notes


## Sources
- RTSR1/FTSR1 edge selection: RM0394, EXTI section; registers in [[STM32L412 EXTI]] (from
  `STM32L412.svd`).
- `GPIO_MODE_IT_FALLING`: `stm32l4xx_hal_gpio.h` (ST STM32L4 HAL), UM1884.
- Modules 3 and 4: [03_gpio_uart/README.md](../../03_gpio_uart/README.md),
  [04_timers_interrupts/README.md](../../04_timers_interrupts/README.md)
