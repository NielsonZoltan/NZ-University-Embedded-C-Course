---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 46bb531fe29e
---
# RCC_APB2RSTR

**APB2 peripheral reset register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x040` |
| Address | RCC: `0x40021040` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->APB2RSTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [17] | [[RCC_APB2RSTR.TIM16RST|TIM16RST]] | read-write | TIM16 timer reset |
| [16] | [[RCC_APB2RSTR.TIM15RST|TIM15RST]] | read-write | TIM15 timer reset |
| [14] | [[RCC_APB2RSTR.USART1RST|USART1RST]] | read-write | USART1 reset |
| [12] | [[RCC_APB2RSTR.SPI1RST|SPI1RST]] | read-write | SPI1 reset |
| [11] | [[RCC_APB2RSTR.TIM1RST|TIM1RST]] | read-write | TIM1 timer reset |
| [0] | [[RCC_APB2RSTR.SYSCFGRST|SYSCFGRST]] | read-write | System configuration (SYSCFG) reset |

## Driver functions that use it
[[LL_APB2_GRP1_ForceReset]], [[LL_APB2_GRP1_ReleaseReset]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
