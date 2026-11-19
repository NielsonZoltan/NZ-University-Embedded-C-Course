---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 8b570b86e553
---
# RCC_APB1ENR2

**APB1 peripheral clock enable register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x05C` |
| Address | RCC: `0x4002105C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->APB1ENR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [5] | [[RCC_APB1ENR2.LPTIM2EN|LPTIM2EN]] | read-write | LPTIM2EN |
| [0] | [[RCC_APB1ENR2.LPUART1EN|LPUART1EN]] | read-write | Low power UART 1 clock enable |

## Driver functions that use it
[[LL_APB1_GRP2_DisableClock]], [[LL_APB1_GRP2_EnableClock]], [[LL_APB1_GRP2_IsEnabledClock]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
