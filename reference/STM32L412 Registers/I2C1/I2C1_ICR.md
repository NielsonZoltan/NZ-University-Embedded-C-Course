---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: d13b16e7405e
---
# I2C1_ICR

**Interrupt clear register**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x01C` |
| Address | I2C1: `0x4000541C`, I2C2: `0x4000581C`, I2C3: `0x40005C1C` |
| Reset value | `0x00000000` |
| Access | write-only |
| In C (CMSIS) | `I2C1->ICR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [13] | [[I2C1_ICR.ALERTCF|ALERTCF]] | write-only | Alert flag clear |
| [12] | [[I2C1_ICR.TIMOUTCF|TIMOUTCF]] | write-only | Timeout detection flag clear |
| [11] | [[I2C1_ICR.PECCF|PECCF]] | write-only | PEC Error flag clear |
| [10] | [[I2C1_ICR.OVRCF|OVRCF]] | write-only | Overrun/Underrun flag clear |
| [9] | [[I2C1_ICR.ARLOCF|ARLOCF]] | write-only | Arbitration lost flag clear |
| [8] | [[I2C1_ICR.BERRCF|BERRCF]] | write-only | Bus error flag clear |
| [5] | [[I2C1_ICR.STOPCF|STOPCF]] | write-only | Stop detection flag clear |
| [4] | [[I2C1_ICR.NACKCF|NACKCF]] | write-only | Not Acknowledge flag clear |
| [3] | [[I2C1_ICR.ADDRCF|ADDRCF]] | write-only | Address Matched flag clear |

## Driver functions that use it
[[LL_I2C_ClearFlag_ADDR]], [[LL_I2C_ClearFlag_ARLO]], [[LL_I2C_ClearFlag_BERR]], [[LL_I2C_ClearFlag_NACK]], [[LL_I2C_ClearFlag_OVR]], [[LL_I2C_ClearFlag_STOP]], [[LL_I2C_ClearSMBusFlag_ALERT]], [[LL_I2C_ClearSMBusFlag_PECERR]], [[LL_I2C_ClearSMBusFlag_TIMEOUT]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
