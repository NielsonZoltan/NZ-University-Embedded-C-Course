---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: ca62d52398f5
---
# I2C1_ISR

**Interrupt and Status register**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x018` |
| Address | I2C1: `0x40005418`, I2C2: `0x40005818`, I2C3: `0x40005C18` |
| Reset value | `0x00000001` |
| In C (CMSIS) | `I2C1->ISR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [23:17] | [[I2C1_ISR.ADDCODE|ADDCODE]] | read-only | Address match code (Slave mode) |
| [16] | [[I2C1_ISR.DIR|DIR]] | read-only | Transfer direction (Slave mode) |
| [15] | [[I2C1_ISR.BUSY|BUSY]] | read-only | Bus busy |
| [13] | [[I2C1_ISR.ALERT|ALERT]] | read-only | SMBus alert |
| [12] | [[I2C1_ISR.TIMEOUT|TIMEOUT]] | read-only | Timeout or t_low detection flag |
| [11] | [[I2C1_ISR.PECERR|PECERR]] | read-only | PEC Error in reception |
| [10] | [[I2C1_ISR.OVR|OVR]] | read-only | Overrun/Underrun (slave mode) |
| [9] | [[I2C1_ISR.ARLO|ARLO]] | read-only | Arbitration lost |
| [8] | [[I2C1_ISR.BERR|BERR]] | read-only | Bus error |
| [7] | [[I2C1_ISR.TCR|TCR]] | read-only | Transfer Complete Reload |
| [6] | [[I2C1_ISR.TC|TC]] | read-only | Transfer Complete (master mode) |
| [5] | [[I2C1_ISR.STOPF|STOPF]] | read-only | Stop detection flag |
| [4] | [[I2C1_ISR.NACKF|NACKF]] | read-only | Not acknowledge received flag |
| [3] | [[I2C1_ISR.ADDR|ADDR]] | read-only | Address matched (slave mode) |
| [2] | [[I2C1_ISR.RXNE|RXNE]] | read-only | Receive data register not empty (receivers) |
| [1] | [[I2C1_ISR.TXIS|TXIS]] | read-write | Transmit interrupt status (transmitters) |
| [0] | [[I2C1_ISR.TXE|TXE]] | read-write | Transmit data register empty (transmitters) |

## Driver functions that use it
[[LL_I2C_ClearFlag_TXE]], [[LL_I2C_GetAddressMatchCode]], [[LL_I2C_GetTransferDirection]], [[LL_I2C_IsActiveFlag_ADDR]], [[LL_I2C_IsActiveFlag_ARLO]], [[LL_I2C_IsActiveFlag_BERR]], [[LL_I2C_IsActiveFlag_BUSY]], [[LL_I2C_IsActiveFlag_NACK]], [[LL_I2C_IsActiveFlag_OVR]], [[LL_I2C_IsActiveFlag_RXNE]], [[LL_I2C_IsActiveFlag_STOP]], [[LL_I2C_IsActiveFlag_TC]], [[LL_I2C_IsActiveFlag_TCR]], [[LL_I2C_IsActiveFlag_TXE]], [[LL_I2C_IsActiveFlag_TXIS]], [[LL_I2C_IsActiveSMBusFlag_ALERT]], [[LL_I2C_IsActiveSMBusFlag_PECERR]], [[LL_I2C_IsActiveSMBusFlag_TIMEOUT]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
