---
tags: [concept, gpio, group-external-interrupts]
status: seed
aliases: ["SYSCFG"]
---
# System Configuration Controller

## The idea
STM32 peripheral routing EXTI lines to ports and holding misc settings like memory remap.

SYSCFG is a small "odds and ends" peripheral on APB2. On the STM32L412 its registers are:

| Register | Job |
|---|---|
| `EXTICR1`..`EXTICR4` | choose which port feeds each [[EXTI Line\|EXTI line]] 0-15 |
| `MEMRMP` | which memory appears at address `0x00000000` (flash, system memory, SRAM ...) |
| `CFGR1` | miscellaneous: FPU exception interrupt enables, I2C Fast-mode Plus drive, and more |
| `CFGR2` | links fault signals (core lockup, PVD, SRAM2 parity error) to the timers' break inputs |
| `SCSR`, `SWPR`, `SKR` | SRAM2 erase and write protection |

## Why it matters
- Its clock is **separate** and off after reset. An EXTI on any port other than A "doesn't work"
  if `SYSCFGEN` in `RCC_APB2ENR` was never set, because the `EXTICR` writes are ignored and every line
  stays on port A.
- When you jump to a bootloader or run code from RAM, `MEMRMP` and the vector table location are
  part of the picture.

## In our designs
- CubeMX projects enable the SYSCFG clock in `HAL_MspInit()` (`__HAL_RCC_SYSCFG_CLK_ENABLE()`), and
  `HAL_GPIO_Init()` writes `EXTICR` for EXTI pins, so module 3 needs no SYSCFG code of its own.
- Module 4's LL example turns on the SYSCFG clock explicitly
  (`LL_APB2_GRP1_EnableClock(LL_APB2_GRP1_PERIPH_SYSCFG)`).
- Register details: [[STM32L412 SYSCFG]].

## Related
- [[EXTI Line]]
- [[STM32L412 SYSCFG]]
- [[EXTI]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Which SYSCFG register routes PB9 to EXTI line 9?
- Why might an EXTI on PA0 work while the same code on PB0 never fires?
- Name one SYSCFG job that has nothing to do with GPIO.

## My notes


## Sources
- SYSCFG registers and functions: RM0394, "System configuration controller (SYSCFG)" section;
  register list in [[STM32L412 SYSCFG]] (from `STM32L412.svd`).
- `SYSCFGEN`: [[RCC_APB2ENR]]; `HAL_MspInit` contents: STM32CubeMX-generated `stm32l4xx_hal_msp.c`.
- Module 4 LL example: [04_timers_interrupts/examples/led_toggle_ll.c](../../04_timers_interrupts/examples/led_toggle_ll.c)
