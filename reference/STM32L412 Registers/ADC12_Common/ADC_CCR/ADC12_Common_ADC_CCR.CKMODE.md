---
tags: [reference, bitfield, stm32l412, adc]
status: stub
gen: 8320d8f48cb9
---
# ADC12_Common_ADC_CCR.CKMODE

**ADC clock mode These bits are set and cleared by software to define the ADC clock scheme (which is common to both master and slave ADCs): In all synchronous clock modes, there is no jitter in the delay from a timer trigger to the start of a conversion. Note: The software is allowed to write these bits only when the ADCs are disabled (ADCAL = 0, JADSTART = 0, ADSTART = 0, ADSTP = 0, ADDIS = 0 and ADEN = 0).**

| | |
|---|---|
| Register | [[ADC12_Common_ADC_CCR]] |
| Bits | `[17:16]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |

## Values
| Value | Name | Meaning |
|---|---|---|
| `0x0` | B_0x0 | CK_ADCx (x = 123) (Asynchronous clock mode), generated at product level (refer to Section 6: Reset and clock control (RCC)) |
| `0x1` | B_0x1 | HCLK/1 (Synchronous clock mode). This configuration must be enabled only if the AHB clock prescaler is set (HPRE[3:0] = 0xxx in RCC_CFGR register) and if the system clock has a 50% duty cycle. |
| `0x2` | B_0x2 | HCLK/2 (Synchronous clock mode) |
| `0x3` | B_0x3 | HCLK/4 (Synchronous clock mode) |

## Related
- [[ADC12_Common_ADC_CCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
