---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 5dba2d416ce4
---
# ADC1_ADC_TR1.LT1

**Analog watchdog 1 lower threshold These bits are written by software to define the lower threshold for the analog watchdog 1. Refer to Section 16.4.28: Analog window watchdog (AWD1EN, JAWD1EN, AWD1SGL, AWD1CH, AWD2CH, AWD3CH, AWD_HTx, AWD_LTx, AWDx) Note: The software is allowed to write these bits only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_TR1]] |
| Bits | `[11:0]` (12 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Related
- [[ADC1_ADC_TR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
