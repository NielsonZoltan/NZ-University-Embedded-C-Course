---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 06a7febc04e1
---
# RCC_AHB3RSTR

**AHB3 peripheral reset register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x030` |
| Address | RCC: `0x40021030` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->AHB3RSTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[RCC_AHB3RSTR.QSPIRST|QSPIRST]] | read-write | Quad SPI memory interface reset |

## Driver functions that use it
[[LL_AHB3_GRP1_ForceReset]], [[LL_AHB3_GRP1_ReleaseReset]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
