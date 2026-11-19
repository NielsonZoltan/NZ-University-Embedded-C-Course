---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 2bbcbf8f968e
---
# RCC_AHB3SMENR

**AHB3 peripheral clocks enable in Sleep and Stop modes register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x070` |
| Address | RCC: `0x40021070` |
| Reset value | `0x00000100` |
| Access | read-write |
| In C (CMSIS) | `RCC->AHB3SMENR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8] | [[RCC_AHB3SMENR.QSPISMEN|QSPISMEN]] | read-write | QSPISMEN |

## Driver functions that use it
[[LL_AHB3_GRP1_EnableClockStopSleep]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
