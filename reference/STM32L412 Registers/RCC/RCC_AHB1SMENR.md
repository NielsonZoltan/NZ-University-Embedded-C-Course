---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: ca5a30a62cc0
---
# RCC_AHB1SMENR

**AHB1 peripheral clocks enable in Sleep and Stop modes register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x068` |
| Address | RCC: `0x40021068` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->AHB1SMENR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[RCC_AHB1SMENR.TSCSMEN|TSCSMEN]] | read-write | Touch Sensing Controller clocks enable during Sleep and Stop modes |
| [12] | [[RCC_AHB1SMENR.CRCSMEN|CRCSMEN]] | read-write | CRCSMEN |
| [9] | [[RCC_AHB1SMENR.SRAM1SMEN|SRAM1SMEN]] | read-write | SRAM1 interface clocks enable during Sleep and Stop modes |
| [8] | [[RCC_AHB1SMENR.FLASHSMEN|FLASHSMEN]] | read-write | Flash memory interface clocks enable during Sleep and Stop modes |
| [1] | [[RCC_AHB1SMENR.DMA2SMEN|DMA2SMEN]] | read-write | DMA2 clocks enable during Sleep and Stop modes |
| [0] | [[RCC_AHB1SMENR.DMA1SMEN|DMA1SMEN]] | read-write | DMA1 clocks enable during Sleep and Stop modes |

## Driver functions that use it
[[LL_AHB1_GRP1_DisableClockStopSleep]], [[LL_AHB1_GRP1_EnableClockStopSleep]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
