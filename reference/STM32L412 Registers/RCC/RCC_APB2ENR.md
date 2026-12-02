---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 932ce14c9171
---
# RCC_APB2ENR

**APB2ENR**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x060` |
| Address | RCC: `0x40021060` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->APB2ENR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [17] | [[RCC_APB2ENR.TIM16EN|TIM16EN]] | read-write | TIM16 timer clock enable |
| [16] | [[RCC_APB2ENR.TIM15EN|TIM15EN]] | read-write | TIM15 timer clock enable |
| [14] | [[RCC_APB2ENR.USART1EN|USART1EN]] | read-write | USART1clock enable |
| [12] | [[RCC_APB2ENR.SPI1EN|SPI1EN]] | read-write | SPI1 clock enable |
| [11] | [[RCC_APB2ENR.TIM1EN|TIM1EN]] | read-write | TIM1 timer clock enable |
| [7] | [[RCC_APB2ENR.FIREWALLEN|FIREWALLEN]] | read-write | Firewall clock enable |
| [0] | [[RCC_APB2ENR.SYSCFGEN|SYSCFGEN]] | read-write | SYSCFG clock enable |

## Driver functions that use it
[[LL_APB2_GRP1_DisableClock]], [[LL_APB2_GRP1_EnableClock]], [[LL_APB2_GRP1_IsEnabledClock]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
