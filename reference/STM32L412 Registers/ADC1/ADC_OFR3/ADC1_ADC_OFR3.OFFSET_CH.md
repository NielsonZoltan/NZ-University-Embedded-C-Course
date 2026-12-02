---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 7b28a6894523
---
# ADC1_ADC_OFR3.OFFSET_CH

**Channel selection for the data offset y These bits are written by software to define the channel to which the offset programmed into bits OFFSETy[11:0] applies. Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing). Note: Some channels are not connected physically and must not be selected for the data offset y.**

| | |
|---|---|
| Register | [[ADC1_ADC_OFR3]] |
| Bits | `[30:26]` (5 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Related
- [[ADC1_ADC_OFR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
