---
tags: [concept, stm32, group-documents]
status: seed
---
# Application Note

## The idea
ST documents explaining how to use a feature well, e.g. AN4013 on timers.

## Why it matters
The reference manual says what each register bit does; application notes say how to use a feature well and what to watch for: timer modes, ADC accuracy, GPIO low-power settings, PCB layout for the oscillator. They often save hours of trial and error.

## In our designs
- AN4899 explains the GPIO settings for low power and hardware design; AN4013 covers the timer modes used in Module 4.
- Search st.com by feature name plus 'application note'; the product page lists the ones that apply to the chip.

## Related
- [[Reference Manual]]
- [[STM32 Ecosystem - Index]]

## Check yourself
- What does an application note give you that the reference manual doesn't?
- Where would you look first for advice on unused-pin settings for low power?

## My notes


## Sources
- ST AN4899, *STM32 GPIO configuration for hardware settings and low-power consumption*.
- ST AN4013, *Introduction to timers for STM32 MCU series*.

