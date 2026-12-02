---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 4fca6d7a7748
---
# ADC12_Common_ADC_CCR.DMACFG

**DMA configuration (for dual ADC mode) This bit is set and cleared by software to select between two DMA modes of operation and is effective only when DMAEN = 1. For more details, refer to Section : Managing conversions using the DMA Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC12_Common_ADC_CCR]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | DMA One Shot mode selected |
| `0x1` | B_0x1 | DMA Circular mode selected |

## Related
- [[ADC12_Common_ADC_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
