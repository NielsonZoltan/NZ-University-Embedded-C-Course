---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: a14f5c24209c
---
# ADC1_ADC_CFGR.OVRMOD

**Overrun mode This bit is set and cleared by software and configure the way data overrun is managed. Note: The software is allowed to write this bit only when ADSTART = 0 (which ensures that no regular conversion is ongoing).**

| | |
|---|---|
| Register | [[ADC1_ADC_CFGR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | ADC_DR register is preserved with the old data when an overrun is detected. |
| `0x1` | B_0x1 | ADC_DR register is overwritten with the last conversion result when an overrun is detected. |

## Related
- [[ADC1_ADC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
