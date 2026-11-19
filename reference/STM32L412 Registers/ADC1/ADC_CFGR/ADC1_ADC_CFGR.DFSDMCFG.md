---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: ac9f9ffad8eb
---
# ADC1_ADC_CFGR.DFSDMCFG

**DFSDM mode configuration This bit is set and cleared by software to enable the DFSDM mode. It is effective only when DMAEN = 0. Note: To make sure no conversion is ongoing, the software is allowed to write this bit only when ADSTART= 0 and JADSTART= 0.**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | DFSDM mode disabled |
| `0x1` | B_0x1 | DFSDM mode enabled |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
