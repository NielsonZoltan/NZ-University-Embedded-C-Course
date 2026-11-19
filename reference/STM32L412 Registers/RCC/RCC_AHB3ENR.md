---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 6566785cd9e2
---
# RCC_AHB3ENR

**AHB3 peripheral clock enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x050` |
| Address | RCC: `0x40021050` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->AHB3ENR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[RCC_AHB3ENR.QSPIEN|QSPIEN]] | read-write | QSPIEN |

## Driver functions that use it
[[LL_AHB3_GRP1_DisableClock]], [[LL_AHB3_GRP1_EnableClock]], [[LL_AHB3_GRP1_IsEnabledClock]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
