---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 88808d4fb4ab
---
# RCC_APB2SMENR

**APB2SMENR**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x080` |
| Address | RCC: `0x40021080` |
| Reset value | `0x02357C01` |
| Access | read-write |
| In C (CMSIS) | `RCC->APB2SMENR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [17] | [[RCC_APB2SMENR.TIM16SMEN|TIM16SMEN]] | read-write | TIM16 timer clocks enable during Sleep and Stop modes |
| [16] | [[RCC_APB2SMENR.TIM15SMEN|TIM15SMEN]] | read-write | TIM15 timer clocks enable during Sleep and Stop modes |
| [14] | [[RCC_APB2SMENR.USART1SMEN|USART1SMEN]] | read-write | USART1clocks enable during Sleep and Stop modes |
| [12] | [[RCC_APB2SMENR.SPI1SMEN|SPI1SMEN]] | read-write | SPI1 clocks enable during Sleep and Stop modes |
| [11] | [[RCC_APB2SMENR.TIM1SMEN|TIM1SMEN]] | read-write | TIM1 timer clocks enable during Sleep and Stop modes |
| [0] | [[RCC_APB2SMENR.SYSCFGSMEN|SYSCFGSMEN]] | read-write | SYSCFG clocks enable during Sleep and Stop modes |

## Driver functions that use it
[[LL_APB2_GRP1_DisableClockStopSleep]], [[LL_APB2_GRP1_EnableClockStopSleep]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
