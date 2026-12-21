---
tags: [concept, gpio, group-external-interrupts]
status: seed
---
# EXTI

## The idea
The extended interrupt controller: turns pin edges (and some internal events) into interrupts or wake-ups.

The EXTI sits between the pins (and some internal signals) and the [[NVIC]]. For each of its
[[EXTI Line|lines]] it has:

| Register (STM32L4) | Per line |
|---|---|
| `RTSR1` / `FTSR1` | trigger on [[Edge Detection\|rising and/or falling edge]] |
| `IMR1` | interrupt mask: 1 = the edge raises an interrupt |
| `EMR1` | event mask: 1 = the edge raises an event (wakes the CPU from `WFE`, no handler) |
| `PR1` | pending flag: set by the edge, cleared by **writing 1** |
| `SWIER1` | software trigger, for testing |

(`...2` registers cover the higher line numbers.) Lines 0-15 are the GPIO lines; the rest come from
inside the chip (for example the PVD, the RTC and wake-up signals from some peripherals; the full
list is in the reference manual).

The GPIO edge detectors keep working while the core is stopped, so EXTI lines can wake the chip from low-power modes such
as [[Stop Mode]].

## Why it matters
- It's how a pin interrupts the CPU. Typical uses: buttons, a sensor's "data ready" or alarm output,
  wake-up from sleep.
- **Clear the pending bit** in the handler, or the interrupt fires again as soon as it returns.
- Several lines share one NVIC vector, so the handler must check which line fired.

## In our designs
- On the STM32L412, lines 0-4 each have their own vector (`EXTI0_IRQn` .. `EXTI4_IRQn`); lines 5-9
  share `EXTI9_5_IRQn` and lines 10-15 share `EXTI15_10_IRQn` (see the reference list
  [[EXTI15_10_IRQn]]).
- Module 3's button on PA12 is EXTI line 12, so it arrives through `EXTI15_10_IRQHandler()`. The
  generated handler calls `HAL_GPIO_EXTI_IRQHandler(GPIO_PIN_12)`, which clears `PR1` bit 12 and then
  calls your `HAL_GPIO_EXTI_Callback(GPIO_Pin)`. That's why the callback checks
  `GPIO_Pin == GPIO_PIN_12`.
- Module 4 task 2 uses the same EXTI to timestamp button presses with TIM2.

## Related
- [[EXTI Line]]
- [[STM32L412 EXTI]]
- [[NVIC]]
- [[HAL_GPIO_EXTI_IRQHandler]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Trace a button press on PA12 from the pin to your callback: which hardware blocks and which
  functions does it pass through?
- What happens if a handler never clears the EXTI pending bit?
- What is the difference between an EXTI interrupt and an EXTI event?

## My notes


## Sources
- EXTI registers, interrupt vs event, wake-up: RM0394, "Extended interrupts and events controller
  (EXTI)" section; register list in [[STM32L412 EXTI]] (from `STM32L412.svd`).
- Shared vectors: [[EXTI9_5_IRQn]], [[EXTI15_10_IRQn]] (from the STM32L412 vector table).
- HAL flow: `stm32l4xx_hal_gpio.c` (`HAL_GPIO_EXTI_IRQHandler`), UM1884.
- Modules 3 and 4: [03_gpio_uart/README.md](../../03_gpio_uart/README.md),
  [04_timers_interrupts/README.md](../../04_timers_interrupts/README.md)
