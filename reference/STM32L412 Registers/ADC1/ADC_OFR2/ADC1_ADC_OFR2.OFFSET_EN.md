---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 9dc5ee30d046
---
# ADC1_ADC_OFR2.OFFSET_EN

**Offset y enable This bit is written by software to enable or disable the offset programmed into bits OFFSETy[11:0]. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_OFR2]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Related
- [[ADC1_ADC_OFR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
