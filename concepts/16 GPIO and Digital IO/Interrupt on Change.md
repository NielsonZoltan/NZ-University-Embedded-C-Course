---
tags: [concept, gpio, group-external-interrupts]
status: seed
---
# Interrupt on Change

## The idea
An interrupt when an input changes state, the EXTI's main job.

Instead of the CPU checking an input over and over ([[Polling]]), the hardware watches it and
interrupts only when its level changes. MCUs offer this in two styles:

- **Per-line edge interrupts** (STM32 [[EXTI]]): each line has its own edge selection, so "on change"
  means enabling both rising and falling edges.
- **Port-group change interrupts** (for example the pin-change interrupts on AVR microcontrollers):
  one interrupt for any change in a group of pins; the handler compares the port with its last value
  to see which pin changed.

## Why it matters
- The CPU can sleep or do other work and still respond to inputs within microseconds; on a battery
  device this is the difference between polling forever and sleeping until something happens.
- Typical uses: buttons, rotary encoders, a sensor's interrupt or data-ready pin, a wake-up signal.
- It doesn't remove the need for [[Debouncing]] on mechanical inputs, and fast-changing signals
  (like a quickly spun encoder) can produce interrupts faster than the handler keeps up; for those a
  timer's encoder or capture mode is better.

## In our designs
- Module 3's button interrupt is a falling-edge EXTI, i.e. "interrupt on press" rather than on every
  change. Enabling both edges (`GPIO_MODE_IT_RISING_FALLING`) would give press and release.
- Waking the STM32L412 from Stop mode with a pin is done the same way, through an EXTI line.

## Related
- [[EXTI]]
- [[Edge Detection]]
- [[Polling]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- How do you get an "interrupt on any change" from an STM32 EXTI line?
- Why does an interrupt-driven input let a battery device last longer than polling?
- When is a timer mode better than a pin-change interrupt for reading an input?

## My notes


## Sources
- STM32 EXTI edge configuration and wake-up: RM0394, EXTI section.
- AVR pin-change interrupts: Microchip ATmega328P datasheet, "External Interrupts" chapter.
- `GPIO_MODE_IT_RISING_FALLING`: `stm32l4xx_hal_gpio.h` (ST STM32L4 HAL), UM1884.
