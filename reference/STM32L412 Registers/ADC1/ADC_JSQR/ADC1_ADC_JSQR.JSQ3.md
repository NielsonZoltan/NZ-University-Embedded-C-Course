---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 6c0e670f81c9
---
# ADC1_ADC_JSQR.JSQ3

**3rd conversion in the injected sequence These bits are written by software with the channel number (0 to 18) assigned as the 3rd in the injected conversion sequence. Note: The software is allowed to write these bits only when JADSTART = 0 (which ensures that no injected conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_JSQR]] |
| Bits | `[24:20]` (5 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Related
- [[ADC1_ADC_JSQR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
