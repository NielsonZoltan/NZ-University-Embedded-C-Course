---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: 7a7bc4cab25f
---
# I2C1_TIMINGR

**Timing register**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x010` |
| Address | I2C1: `0x40005410`, I2C2: `0x40005810`, I2C3: `0x40005C10` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `I2C1->TIMINGR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:28] | [[I2C1_TIMINGR.PRESC|PRESC]] | read-write | Timing prescaler |
| [23:20] | [[I2C1_TIMINGR.SCLDEL|SCLDEL]] | read-write | Data setup time |
| [19:16] | [[I2C1_TIMINGR.SDADEL|SDADEL]] | read-write | Data hold time |
| [15:8] | [[I2C1_TIMINGR.SCLH|SCLH]] | read-write | SCL high period (master mode) |
| [7:0] | [[I2C1_TIMINGR.SCLL|SCLL]] | read-write | SCL low period (master mode) |

## Driver functions that use it
[[LL_I2C_GetClockHighPeriod]], [[LL_I2C_GetClockLowPeriod]], [[LL_I2C_GetDataHoldTime]], [[LL_I2C_GetDataSetupTime]], [[LL_I2C_GetTimingPrescaler]], [[LL_I2C_SetTiming]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
