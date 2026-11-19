---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 5ac4628cee34
---
# ADC1_ADC_CFGR.DISCNUM

**Discontinuous mode channel count These bits are written by software to define the number of regular channels to be converted in discontinuous mode, after receiving an external trigger. ... Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing). Note: When dual mode is enabled (DUAL bits in ADCx_CCR register are not equal to zero), the bits DISCNUM[2:0] of the slave ADC are no more writable and their content is equal to the bits DISCNUM[2:0] of the master ADC.**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[19:17]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | 1 channel |
| `0x1` | B_0x1 | 2 channels |
| `0x7` | B_0x7 | 8 channels |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
