---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 7dc36ff1c944
---
# ADC1_ADC_CFGR.JQDIS

**Injected Queue disable These bits are set and cleared by software to disable the Injected Queue mechanism : Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no regular nor injected conversion is ongoing). Note: A set or reset of JQDIS bit causes the injected queue to be flushed and the JSQR register is cleared.**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Injected Queue enabled |
| `0x1` | B_0x1 | Injected Queue disabled |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
