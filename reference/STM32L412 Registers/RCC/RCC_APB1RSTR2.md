---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 6c31d0015dd2
---
# RCC_APB1RSTR2

**APB1 peripheral reset register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x03C` |
| Address | RCC: `0x4002103C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->APB1RSTR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [5] | [[RCC_APB1RSTR2.LPTIM2RST|LPTIM2RST]] | read-write | Low-power timer 2 reset |
| [0] | [[RCC_APB1RSTR2.LPUART1RST|LPUART1RST]] | read-write | Low-power UART 1 reset |

## Driver functions that use it
[[LL_APB1_GRP2_ForceReset]], [[LL_APB1_GRP2_ReleaseReset]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
