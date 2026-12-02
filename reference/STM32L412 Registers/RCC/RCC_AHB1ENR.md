---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 0e03e9eacc87
---
# RCC_AHB1ENR

**AHB1 peripheral clock enable register**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x048` |
| Address | RCC: `0x40021048` |
| Reset value | `0x00000100` |
| Access | read-write |
| In C (CMSIS) | `RCC->AHB1ENR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [16] | [[RCC_AHB1ENR.TSCEN|TSCEN]] | read-write | Touch Sensing Controller clock enable |
| [12] | [[RCC_AHB1ENR.CRCEN|CRCEN]] | read-write | CRC clock enable |
| [8] | [[RCC_AHB1ENR.FLASHEN|FLASHEN]] | read-write | Flash memory interface clock enable |
| [1] | [[RCC_AHB1ENR.DMA2EN|DMA2EN]] | read-write | DMA2 clock enable |
| [0] | [[RCC_AHB1ENR.DMA1EN|DMA1EN]] | read-write | DMA1 clock enable |

## Driver functions that use it
[[LL_AHB1_GRP1_DisableClock]], [[LL_AHB1_GRP1_EnableClock]], [[LL_AHB1_GRP1_IsEnabledClock]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
