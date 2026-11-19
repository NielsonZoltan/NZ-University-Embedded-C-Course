---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: da92d42c3609
---
# ADC1_ADC_CFGR.AUTDLY

**Delayed conversion mode This bit is set and cleared by software to enable/disable the Auto Delayed Conversion mode. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: When dual mode is enabled (DUAL bits in ADCx_CCR register are not equal to zero), the bit AUTDLY of the slave ADC is no more writable and its content is equal to the bit AUTDLY of the master ADC.**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Auto-delayed conversion mode off |
| `0x1` | B_0x1 | Auto-delayed conversion mode on |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
