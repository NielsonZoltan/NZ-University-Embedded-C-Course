---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: fa6c823fab9f
---
# I2C1_CR1

**Control register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x000` |
| Address | I2C1: `0x40005400`, I2C2: `0x40005800`, I2C3: `0x40005C00` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `I2C1->CR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [23] | [[I2C1_CR1.PECEN|PECEN]] | read-write | PEC enable |
| [22] | [[I2C1_CR1.ALERTEN|ALERTEN]] | read-write | SMBUS alert enable |
| [21] | [[I2C1_CR1.SMBDEN|SMBDEN]] | read-write | SMBus Device Default address enable |
| [20] | [[I2C1_CR1.SMBHEN|SMBHEN]] | read-write | SMBus Host address enable |
| [19] | [[I2C1_CR1.GCEN|GCEN]] | read-write | General call enable |
| [18] | [[I2C1_CR1.WUPEN|WUPEN]] | read-write | Wakeup from STOP enable |
| [17] | [[I2C1_CR1.NOSTRETCH|NOSTRETCH]] | read-write | Clock stretching disable |
| [16] | [[I2C1_CR1.SBC|SBC]] | read-write | Slave byte control |
| [15] | [[I2C1_CR1.RXDMAEN|RXDMAEN]] | read-write | DMA reception requests enable |
| [14] | [[I2C1_CR1.TXDMAEN|TXDMAEN]] | read-write | DMA transmission requests enable |
| [12] | [[I2C1_CR1.ANFOFF|ANFOFF]] | read-write | Analog noise filter OFF |
| [11:8] | [[I2C1_CR1.DNF|DNF]] | read-write | Digital noise filter |
| [7] | [[I2C1_CR1.ERRIE|ERRIE]] | read-write | Error interrupts enable |
| [6] | [[I2C1_CR1.TCIE|TCIE]] | read-write | Transfer Complete interrupt enable |
| [5] | [[I2C1_CR1.STOPIE|STOPIE]] | read-write | STOP detection Interrupt enable |
| [4] | [[I2C1_CR1.NACKIE|NACKIE]] | read-write | Not acknowledge received interrupt enable |
| [3] | [[I2C1_CR1.ADDRIE|ADDRIE]] | read-write | Address match interrupt enable (slave only) |
| [2] | [[I2C1_CR1.RXIE|RXIE]] | read-write | RX Interrupt enable |
| [1] | [[I2C1_CR1.TXIE|TXIE]] | read-write | TX Interrupt enable |
| [0] | [[I2C1_CR1.PE|PE]] | read-write | Peripheral enable |

## Driver functions that use it
[[LL_I2C_ConfigFilters]], [[LL_I2C_Disable]], [[LL_I2C_DisableAnalogFilter]], [[LL_I2C_DisableClockStretching]], [[LL_I2C_DisableDMAReq_RX]], [[LL_I2C_DisableDMAReq_TX]], [[LL_I2C_DisableGeneralCall]], [[LL_I2C_DisableIT_ADDR]], [[LL_I2C_DisableIT_ERR]], [[LL_I2C_DisableIT_NACK]], [[LL_I2C_DisableIT_RX]], [[LL_I2C_DisableIT_STOP]], [[LL_I2C_DisableIT_TC]], [[LL_I2C_DisableIT_TX]], [[LL_I2C_DisableSMBusAlert]], [[LL_I2C_DisableSMBusPEC]], [[LL_I2C_DisableSlaveByteControl]], [[LL_I2C_DisableWakeUpFromStop]], [[LL_I2C_Enable]], [[LL_I2C_EnableAnalogFilter]], [[LL_I2C_EnableClockStretching]], [[LL_I2C_EnableDMAReq_RX]], [[LL_I2C_EnableDMAReq_TX]], [[LL_I2C_EnableGeneralCall]], [[LL_I2C_EnableIT_ADDR]], [[LL_I2C_EnableIT_ERR]], [[LL_I2C_EnableIT_NACK]], [[LL_I2C_EnableIT_RX]], [[LL_I2C_EnableIT_STOP]], [[LL_I2C_EnableIT_TC]], [[LL_I2C_EnableIT_TX]], [[LL_I2C_EnableSMBusAlert]], [[LL_I2C_EnableSMBusPEC]], [[LL_I2C_EnableSlaveByteControl]], [[LL_I2C_EnableWakeUpFromStop]], [[LL_I2C_GetDigitalFilter]], [[LL_I2C_GetMode]], [[LL_I2C_IsEnabled]], [[LL_I2C_IsEnabledAnalogFilter]], [[LL_I2C_IsEnabledClockStretching]], [[LL_I2C_IsEnabledDMAReq_RX]], [[LL_I2C_IsEnabledDMAReq_TX]], [[LL_I2C_IsEnabledGeneralCall]], [[LL_I2C_IsEnabledIT_ADDR]], [[LL_I2C_IsEnabledIT_ERR]], [[LL_I2C_IsEnabledIT_NACK]], [[LL_I2C_IsEnabledIT_RX]], [[LL_I2C_IsEnabledIT_STOP]], [[LL_I2C_IsEnabledIT_TC]], [[LL_I2C_IsEnabledIT_TX]], [[LL_I2C_IsEnabledSMBusAlert]], [[LL_I2C_IsEnabledSMBusPEC]], [[LL_I2C_IsEnabledSlaveByteControl]], [[LL_I2C_IsEnabledWakeUpFromStop]], [[LL_I2C_SetDigitalFilter]], [[LL_I2C_SetMode]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
