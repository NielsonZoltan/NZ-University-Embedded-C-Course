---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 090def73163d
---
# RCC_APB1SMENR2

**APB1 peripheral clocks enable in Sleep and Stop modes register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x07C` |
| Address | RCC: `0x4002107C` |
| Reset value | `0x00000025` |
| Access | read-write |
| In C (CMSIS) | `RCC->APB1SMENR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [5] | [[RCC_APB1SMENR2.LPTIM2SMEN|LPTIM2SMEN]] | read-write | LPTIM2SMEN |
| [0] | [[RCC_APB1SMENR2.LPUART1SMEN|LPUART1SMEN]] | read-write | Low power UART 1 clocks enable during Sleep and Stop modes |

## Driver functions that use it
[[LL_APB1_GRP2_DisableClockStopSleep]], [[LL_APB1_GRP2_EnableClockStopSleep]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
