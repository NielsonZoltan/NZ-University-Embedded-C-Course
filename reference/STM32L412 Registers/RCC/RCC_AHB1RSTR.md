---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 3ef1a6f1624a
---
# RCC_AHB1RSTR

**AHB1 peripheral reset register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x028` |
| Address | RCC: `0x40021028` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `RCC->AHB1RSTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[RCC_AHB1RSTR.TSCRST|TSCRST]] | read-write | Touch Sensing Controller reset |
| [12] | [[RCC_AHB1RSTR.CRCRST|CRCRST]] | read-write | CRC reset |
| [8] | [[RCC_AHB1RSTR.FLASHRST|FLASHRST]] | read-write | Flash memory interface reset |
| [1] | [[RCC_AHB1RSTR.DMA2RST|DMA2RST]] | read-write | DMA2 reset |
| [0] | [[RCC_AHB1RSTR.DMA1RST|DMA1RST]] | read-write | DMA1 reset |

## Driver functions that use it
[[LL_AHB1_GRP1_ForceReset]], [[LL_AHB1_GRP1_ReleaseReset]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
