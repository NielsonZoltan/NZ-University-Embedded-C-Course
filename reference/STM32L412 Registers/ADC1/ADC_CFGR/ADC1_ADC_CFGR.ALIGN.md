---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 650eb64a63b1
---
# ADC1_ADC_CFGR.ALIGN

**Data alignment This bit is set and cleared by software to select right or left alignment. Refer to Section : Data register, data alignment and offset (ADC_DR, OFFSETy, OFFSETy_CH, ALIGN) Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Right alignment |
| `0x1` | B_0x1 | Left alignment |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
