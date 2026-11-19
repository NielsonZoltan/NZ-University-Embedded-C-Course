---
tags: [reference, peripheral, stm32l412, adc]
status: stub
gen: 56dd30e31b53
---
# STM32L412 ADC2

**Analog-to-Digital Converter** (ADC2)

| | |
|---|---|
| Base address | `0x50040100` |
| Group | ADC |
| Same registers as | [[STM32L412 ADC1|ADC1]] |
| In C (CMSIS) | `ADC2->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[ADC1_ADC_ISR|ADC_ISR]] | ADC interrupt and status register | `0x00000000` |
| `+0x004` | [[ADC1_ADC_IER|ADC_IER]] | ADC interrupt enable register | `0x00000000` |
| `+0x008` | [[ADC1_ADC_CR|ADC_CR]] | ADC control register | `0x20000000` |
| `+0x00C` | [[ADC1_ADC_CFGR|ADC_CFGR]] | ADC configuration register | `0x80000000` |
| `+0x010` | [[ADC1_ADC_CFGR2|ADC_CFGR2]] | ADC configuration register 2 | `0x00000000` |
| `+0x014` | [[ADC1_ADC_SMPR1|ADC_SMPR1]] | ADC sample time register 1 | `0x00000000` |
| `+0x018` | [[ADC1_ADC_SMPR2|ADC_SMPR2]] | ADC sample time register 2 | `0x00000000` |
| `+0x020` | [[ADC1_ADC_TR1|ADC_TR1]] | ADC watchdog threshold register 1 | `0x0FFF0000` |
| `+0x024` | [[ADC1_ADC_TR2|ADC_TR2]] | ADC watchdog threshold register 2 | `0x00FF0000` |
| `+0x028` | [[ADC1_ADC_TR3|ADC_TR3]] | ADC watchdog threshold register 3 | `0x00FF0000` |
| `+0x030` | [[ADC1_ADC_SQR1|ADC_SQR1]] | ADC regular sequence register 1 | `0x00000000` |
| `+0x034` | [[ADC1_ADC_SQR2|ADC_SQR2]] | ADC regular sequence register 2 | `0x00000000` |
| `+0x038` | [[ADC1_ADC_SQR3|ADC_SQR3]] | ADC regular sequence register 3 | `0x00000000` |
| `+0x03C` | [[ADC1_ADC_SQR4|ADC_SQR4]] | ADC regular sequence register 4 | `0x00000000` |
| `+0x040` | [[ADC1_ADC_DR|ADC_DR]] | ADC regular data register | `0x00000000` |
| `+0x04C` | [[ADC1_ADC_JSQR|ADC_JSQR]] | ADC injected sequence register | `0x00000000` |
| `+0x060` | [[ADC1_ADC_OFR1|ADC_OFR1]] | ADC offset 1 register | `0x00000000` |
| `+0x064` | [[ADC1_ADC_OFR2|ADC_OFR2]] | ADC offset 2 register | `0x00000000` |
| `+0x068` | [[ADC1_ADC_OFR3|ADC_OFR3]] | ADC offset 3 register | `0x00000000` |
| `+0x06C` | [[ADC1_ADC_OFR4|ADC_OFR4]] | ADC offset 4 register | `0x00000000` |
| `+0x080` | [[ADC1_ADC_JDR1|ADC_JDR1]] | ADC injected channel 1 data register | `0x00000000` |
| `+0x084` | [[ADC1_ADC_JDR2|ADC_JDR2]] | ADC injected channel 2 data register | `0x00000000` |
| `+0x088` | [[ADC1_ADC_JDR3|ADC_JDR3]] | ADC injected channel 3 data register | `0x00000000` |
| `+0x08C` | [[ADC1_ADC_JDR4|ADC_JDR4]] | ADC injected channel 4 data register | `0x00000000` |
| `+0x0A0` | [[ADC1_ADC_AWD2CR|ADC_AWD2CR]] | ADC analog watchdog 2 configuration register | `0x00000000` |
| `+0x0A4` | [[ADC1_ADC_AWD3CR|ADC_AWD3CR]] | ADC analog watchdog 3 configuration register | `0x00000000` |
| `+0x0B0` | [[ADC1_ADC_DIFSEL|ADC_DIFSEL]] | ADC differential mode selection register | `0x00000000` |
| `+0x0B4` | [[ADC1_ADC_CALFACT|ADC_CALFACT]] | ADC calibration factors | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[ADC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
