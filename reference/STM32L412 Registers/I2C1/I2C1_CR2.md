---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: f5ac9066b448
---
# I2C1_CR2

**Control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x004` |
| Address | I2C1: `0x40005404`, I2C2: `0x40005804`, I2C3: `0x40005C04` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `I2C1->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [26] | [[I2C1_CR2.PECBYTE|PECBYTE]] | read-write | Packet error checking byte |
| [25] | [[I2C1_CR2.AUTOEND|AUTOEND]] | read-write | Automatic end mode (master mode) |
| [24] | [[I2C1_CR2.RELOAD|RELOAD]] | read-write | NBYTES reload mode |
| [23:16] | [[I2C1_CR2.NBYTES|NBYTES]] | read-write | Number of bytes |
| [15] | [[I2C1_CR2.NACK|NACK]] | read-write | NACK generation (slave mode) |
| [14] | [[I2C1_CR2.STOP|STOP]] | read-write | Stop generation (master mode) |
| [13] | [[I2C1_CR2.START|START]] | read-write | Start generation |
| [12] | [[I2C1_CR2.HEAD10R|HEAD10R]] | read-write | 10-bit address header only read direction (master receiver mode) |
| [11] | [[I2C1_CR2.ADD10|ADD10]] | read-write | 10-bit addressing mode (master mode) |
| [10] | [[I2C1_CR2.RD_WRN|RD_WRN]] | read-write | Transfer direction (master mode) |
| [9:0] | [[I2C1_CR2.SADD|SADD]] | read-write | Slave address bit (master mode) |

## Driver functions that use it
[[LL_I2C_AcknowledgeNextData]], [[LL_I2C_DisableAuto10BitRead]], [[LL_I2C_DisableAutoEndMode]], [[LL_I2C_DisableReloadMode]], [[LL_I2C_EnableAuto10BitRead]], [[LL_I2C_EnableAutoEndMode]], [[LL_I2C_EnableReloadMode]], [[LL_I2C_EnableSMBusPECCompare]], [[LL_I2C_GenerateStartCondition]], [[LL_I2C_GenerateStopCondition]], [[LL_I2C_GetMasterAddressingMode]], [[LL_I2C_GetSlaveAddr]], [[LL_I2C_GetTransferRequest]], [[LL_I2C_GetTransferSize]], [[LL_I2C_HandleTransfer]], [[LL_I2C_IsEnabledAuto10BitRead]], [[LL_I2C_IsEnabledAutoEndMode]], [[LL_I2C_IsEnabledReloadMode]], [[LL_I2C_IsEnabledSMBusPECCompare]], [[LL_I2C_SetMasterAddressingMode]], [[LL_I2C_SetSlaveAddr]], [[LL_I2C_SetTransferRequest]], [[LL_I2C_SetTransferSize]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
