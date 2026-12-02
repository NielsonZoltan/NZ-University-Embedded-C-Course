---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: fa925f35428d
---
# ADC1_ADC_SQR2.SQ9

**9th conversion in regular sequence These bits are written by software with the channel number (0 to 18) assigned as the 9th in the regular conversion sequence. Note: The software is allowed to write these bits only when ADSTART = 0 (which ensures that no regular conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_SQR2]] |
| Bits | `[28:24]` (5 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Related
- [[ADC1_ADC_SQR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
