---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: d2c0f3d388a4
---
# ADC1_ADC_CFGR2.JOVSE

**Injected Oversampling Enable This bit is set and cleared by software to enable injected oversampling. Note: The software is allowed to write this bit only when ADSTART = 0 and JADSTART = 0 (which ensures that no conversion is ongoing)**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR2]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | Injected Oversampling disabled |
| `0x1` | B_0x1 | Injected Oversampling enabled |

## Related
- [[ADC1_ADC_CFGR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
