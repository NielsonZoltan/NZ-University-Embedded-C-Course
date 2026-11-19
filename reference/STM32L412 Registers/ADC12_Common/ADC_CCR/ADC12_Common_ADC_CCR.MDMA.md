---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 985699e737c1
---
# ADC12_Common_ADC_CCR.MDMA

**Direct memory access mode for dual ADC mode This bitfield is set and cleared by software. Refer to the DMA controller section for more details. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC12_Common_ADC_CCR]] |
| Bits | `[15:14]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | MDMA mode disabled |
| `0x1` | B_0x1 | Enable dual interleaved mode to output to the master channel of DFSDM interface both Master and the Slave result (16-bit data width) |
| `0x2` | B_0x2 | MDMA mode enabled for 12 and 10-bit resolution |
| `0x3` | B_0x3 | MDMA mode enabled for 8 and 6-bit resolution |

## Related
- [[ADC12_Common_ADC_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
