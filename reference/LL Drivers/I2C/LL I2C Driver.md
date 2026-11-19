---
tags: [reference, index, ll, module-i2c]
status: stub
gen: 33b090a2b2fb
---
# LL I2C Driver

ST's thin, register-level **LL** (low-layer) driver for I2C. Source files: `stm32l4xx_ll_i2c*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_I2C_AcknowledgeNextData]] | Prepare the generation of a ACKnowledge or Non ACKnowledge condition after the address receive match code or next received byte. |
| [[LL_I2C_ClearFlag_ADDR]] | Clear Address Matched flag. |
| [[LL_I2C_ClearFlag_ARLO]] | Clear Arbitration lost flag. |
| [[LL_I2C_ClearFlag_BERR]] | Clear Bus error flag. |
| [[LL_I2C_ClearFlag_NACK]] | Clear Not Acknowledge flag. |
| [[LL_I2C_ClearFlag_OVR]] | Clear Overrun/Underrun flag. |
| [[LL_I2C_ClearFlag_STOP]] | Clear Stop detection flag. |
| [[LL_I2C_ClearFlag_TXE]] | Clear Transmit data register empty flag (TXE). |
| [[LL_I2C_ClearSMBusFlag_ALERT]] | Clear SMBus Alert flag. |
| [[LL_I2C_ClearSMBusFlag_PECERR]] | Clear SMBus PEC error flag. |
| [[LL_I2C_ClearSMBusFlag_TIMEOUT]] | Clear SMBus Timeout detection flag. |
| [[LL_I2C_ConfigFilters]] | Configure Noise Filters (Analog and Digital). |
| [[LL_I2C_ConfigSMBusTimeout]] | Configure the SMBus Clock Timeout. |
| [[LL_I2C_DMA_GetRegAddr]] | Get the data register address used for DMA transfer |
| [[LL_I2C_DeInit]] | De-initialize the I2C registers to their default reset values. |
| [[LL_I2C_Disable]] | Disable I2C peripheral (PE = 0). |
| [[LL_I2C_DisableAnalogFilter]] | Disable Analog Noise Filter. |
| [[LL_I2C_DisableAuto10BitRead]] | Disable automatic RESTART Read request condition for 10bit address header (master mode). |
| [[LL_I2C_DisableAutoEndMode]] | Disable automatic STOP condition generation (master mode). |
| [[LL_I2C_DisableClockStretching]] | Disable Clock stretching. |
| [[LL_I2C_DisableDMAReq_RX]] | Disable DMA reception requests. |
| [[LL_I2C_DisableDMAReq_TX]] | Disable DMA transmission requests. |
| [[LL_I2C_DisableGeneralCall]] | Disable General Call. |
| [[LL_I2C_DisableIT_ADDR]] | Disable Address match interrupt (slave mode only). |
| [[LL_I2C_DisableIT_ERR]] | Disable Error interrupts. |
| [[LL_I2C_DisableIT_NACK]] | Disable Not acknowledge received interrupt. |
| [[LL_I2C_DisableIT_RX]] | Disable RXNE interrupt. |
| [[LL_I2C_DisableIT_STOP]] | Disable STOP detection interrupt. |
| [[LL_I2C_DisableIT_TC]] | Disable Transfer Complete interrupt. |
| [[LL_I2C_DisableIT_TX]] | Disable TXIS interrupt. |
| [[LL_I2C_DisableOwnAddress1]] | Disable acknowledge on Own Address1 match address. |
| [[LL_I2C_DisableOwnAddress2]] | Disable acknowledge on Own Address2 match address. |
| [[LL_I2C_DisableReloadMode]] | Disable reload mode (master mode). |
| [[LL_I2C_DisableSMBusAlert]] | Disable SMBus alert (Host or Device mode) |
| [[LL_I2C_DisableSMBusPEC]] | Disable SMBus Packet Error Calculation (PEC). |
| [[LL_I2C_DisableSMBusTimeout]] | Disable the SMBus Clock Timeout. |
| [[LL_I2C_DisableSlaveByteControl]] | Disable hardware byte control in slave mode. |
| [[LL_I2C_DisableWakeUpFromStop]] | Disable Wakeup from STOP. |
| [[LL_I2C_Enable]] | Enable I2C peripheral (PE = 1). |
| [[LL_I2C_EnableAnalogFilter]] | Enable Analog Noise Filter. |
| [[LL_I2C_EnableAuto10BitRead]] | Enable automatic RESTART Read request condition for 10bit address header (master mode). |
| [[LL_I2C_EnableAutoEndMode]] | Enable automatic STOP condition generation (master mode). |
| [[LL_I2C_EnableClockStretching]] | Enable Clock stretching. |
| [[LL_I2C_EnableDMAReq_RX]] | Enable DMA reception requests. |
| [[LL_I2C_EnableDMAReq_TX]] | Enable DMA transmission requests. |
| [[LL_I2C_EnableGeneralCall]] | Enable General Call. |
| [[LL_I2C_EnableIT_ADDR]] | Enable Address match interrupt (slave mode only). |
| [[LL_I2C_EnableIT_ERR]] | Enable Error interrupts. |
| [[LL_I2C_EnableIT_NACK]] | Enable Not acknowledge received interrupt. |
| [[LL_I2C_EnableIT_RX]] | Enable RXNE interrupt. |
| [[LL_I2C_EnableIT_STOP]] | Enable STOP detection interrupt. |
| [[LL_I2C_EnableIT_TC]] | Enable Transfer Complete interrupt. |
| [[LL_I2C_EnableIT_TX]] | Enable TXIS interrupt. |
| [[LL_I2C_EnableOwnAddress1]] | Enable acknowledge on Own Address1 match address. |
| [[LL_I2C_EnableOwnAddress2]] | Enable acknowledge on Own Address2 match address. |
| [[LL_I2C_EnableReloadMode]] | Enable reload mode (master mode). |
| [[LL_I2C_EnableSMBusAlert]] | Enable SMBus alert (Host or Device mode) |
| [[LL_I2C_EnableSMBusPEC]] | Enable SMBus Packet Error Calculation (PEC). |
| [[LL_I2C_EnableSMBusPECCompare]] | Enable internal comparison of the SMBus Packet Error byte (transmission or reception mode). |
| [[LL_I2C_EnableSMBusTimeout]] | Enable the SMBus Clock Timeout. |
| [[LL_I2C_EnableSlaveByteControl]] | Enable hardware byte control in slave mode. |
| [[LL_I2C_EnableWakeUpFromStop]] | Enable Wakeup from STOP. |
| [[LL_I2C_GenerateStartCondition]] | Generate a START or RESTART condition |
| [[LL_I2C_GenerateStopCondition]] | Generate a STOP condition after the current byte transfer (master mode). |
| [[LL_I2C_GetAddressMatchCode]] | Return the slave matched address. |
| [[LL_I2C_GetClockHighPeriod]] | Get the SCL high period setting. |
| [[LL_I2C_GetClockLowPeriod]] | Get the SCL low period setting. |
| [[LL_I2C_GetDataHoldTime]] | Get the SDA hold time. |
| [[LL_I2C_GetDataSetupTime]] | Get the SDA setup time. |
| [[LL_I2C_GetDigitalFilter]] | Get the current Digital Noise Filter configuration. |
| [[LL_I2C_GetMasterAddressingMode]] | Get the Master addressing mode. |
| [[LL_I2C_GetMode]] | Get peripheral mode. |
| [[LL_I2C_GetSMBusPEC]] | Get the SMBus Packet Error byte calculated. |
| [[LL_I2C_GetSMBusTimeoutA]] | Get the SMBus Clock TimeoutA setting. |
| [[LL_I2C_GetSMBusTimeoutAMode]] | Get the SMBus Clock TimeoutA mode. |
| [[LL_I2C_GetSMBusTimeoutB]] | Get the SMBus Extended Cumulative Clock TimeoutB setting. |
| [[LL_I2C_GetSlaveAddr]] | Get the slave address programmed for transfer. |
| [[LL_I2C_GetTimingPrescaler]] | Get the Timing Prescaler setting. |
| [[LL_I2C_GetTransferDirection]] | Indicate the value of transfer direction (slave mode). |
| [[LL_I2C_GetTransferRequest]] | Get the transfer direction requested (master mode). |
| [[LL_I2C_GetTransferSize]] | Get the number of bytes configured for transfer. |
| [[LL_I2C_HandleTransfer]] | Handles I2Cx communication when starting transfer or during transfer (TC or TCR flag are set). |
| [[LL_I2C_Init]] | Initialize the I2C registers according to the specified parameters in I2C_InitStruct. |
| [[LL_I2C_IsActiveFlag_ADDR]] | Indicate the status of Address matched flag (slave mode). |
| [[LL_I2C_IsActiveFlag_ARLO]] | Indicate the status of Arbitration lost flag. |
| [[LL_I2C_IsActiveFlag_BERR]] | Indicate the status of Bus error flag. |
| [[LL_I2C_IsActiveFlag_BUSY]] | Indicate the status of Bus Busy flag. |
| [[LL_I2C_IsActiveFlag_NACK]] | Indicate the status of Not Acknowledge received flag. |
| [[LL_I2C_IsActiveFlag_OVR]] | Indicate the status of Overrun/Underrun flag (slave mode). |
| [[LL_I2C_IsActiveFlag_RXNE]] | Indicate the status of Receive data register not empty flag. |
| [[LL_I2C_IsActiveFlag_STOP]] | Indicate the status of Stop detection flag. |
| [[LL_I2C_IsActiveFlag_TC]] | Indicate the status of Transfer complete flag (master mode). |
| [[LL_I2C_IsActiveFlag_TCR]] | Indicate the status of Transfer complete flag (master mode). |
| [[LL_I2C_IsActiveFlag_TXE]] | Indicate the status of Transmit data register empty flag. |
| [[LL_I2C_IsActiveFlag_TXIS]] | Indicate the status of Transmit interrupt flag. |
| [[LL_I2C_IsActiveSMBusFlag_ALERT]] | Indicate the status of SMBus alert flag. |
| [[LL_I2C_IsActiveSMBusFlag_PECERR]] | Indicate the status of SMBus PEC error flag in reception. |
| [[LL_I2C_IsActiveSMBusFlag_TIMEOUT]] | Indicate the status of SMBus Timeout detection flag. |
| [[LL_I2C_IsEnabled]] | Check if the I2C peripheral is enabled or disabled. |
| [[LL_I2C_IsEnabledAnalogFilter]] | Check if Analog Noise Filter is enabled or disabled. |
| [[LL_I2C_IsEnabledAuto10BitRead]] | Check if automatic RESTART Read request condition for 10bit address header is enabled or disabled. |
| [[LL_I2C_IsEnabledAutoEndMode]] | Check if automatic STOP condition is enabled or disabled. |
| [[LL_I2C_IsEnabledClockStretching]] | Check if Clock stretching is enabled or disabled. |
| [[LL_I2C_IsEnabledDMAReq_RX]] | Check if DMA reception requests are enabled or disabled. |
| [[LL_I2C_IsEnabledDMAReq_TX]] | Check if DMA transmission requests are enabled or disabled. |
| [[LL_I2C_IsEnabledGeneralCall]] | Check if General Call is enabled or disabled. |
| [[LL_I2C_IsEnabledIT_ADDR]] | Check if Address match interrupt is enabled or disabled. |
| [[LL_I2C_IsEnabledIT_ERR]] | Check if Error interrupts are enabled or disabled. |
| [[LL_I2C_IsEnabledIT_NACK]] | Check if Not acknowledge received interrupt is enabled or disabled. |
| [[LL_I2C_IsEnabledIT_RX]] | Check if the RXNE Interrupt is enabled or disabled. |
| [[LL_I2C_IsEnabledIT_STOP]] | Check if STOP detection interrupt is enabled or disabled. |
| [[LL_I2C_IsEnabledIT_TC]] | Check if Transfer Complete interrupt is enabled or disabled. |
| [[LL_I2C_IsEnabledIT_TX]] | Check if the TXIS Interrupt is enabled or disabled. |
| [[LL_I2C_IsEnabledOwnAddress1]] | Check if Own Address1 acknowledge is enabled or disabled. |
| [[LL_I2C_IsEnabledOwnAddress2]] | Check if Own Address1 acknowledge is enabled or disabled. |
| [[LL_I2C_IsEnabledReloadMode]] | Check if reload mode is enabled or disabled. |
| [[LL_I2C_IsEnabledSMBusAlert]] | Check if SMBus alert (Host or Device mode) is enabled or disabled. |
| [[LL_I2C_IsEnabledSMBusPEC]] | Check if SMBus Packet Error Calculation (PEC) is enabled or disabled. |
| [[LL_I2C_IsEnabledSMBusPECCompare]] | Check if the SMBus Packet Error byte internal comparison is requested or not. |
| [[LL_I2C_IsEnabledSMBusTimeout]] | Check if the SMBus Clock Timeout is enabled or disabled. |
| [[LL_I2C_IsEnabledSlaveByteControl]] | Check if hardware byte control in slave mode is enabled or disabled. |
| [[LL_I2C_IsEnabledWakeUpFromStop]] | Check if Wakeup from STOP is enabled or disabled. |
| [[LL_I2C_ReceiveData8]] | Read Receive Data register. |
| [[LL_I2C_SetDigitalFilter]] | Configure Digital Noise Filter. |
| [[LL_I2C_SetMasterAddressingMode]] | Configure the Master to operate in 7-bit or 10-bit addressing mode. |
| [[LL_I2C_SetMode]] | Configure peripheral mode. |
| [[LL_I2C_SetOwnAddress1]] | Set the Own Address1. |
| [[LL_I2C_SetOwnAddress2]] | Set the 7bits Own Address2. |
| [[LL_I2C_SetSMBusTimeoutA]] | Configure the SMBus Clock TimeoutA (SCL low timeout or SCL and SDA high timeout depends on TimeoutA mode). |
| [[LL_I2C_SetSMBusTimeoutAMode]] | Set the SMBus Clock TimeoutA mode. |
| [[LL_I2C_SetSMBusTimeoutB]] | Configure the SMBus Extended Cumulative Clock TimeoutB (Master or Slave mode). |
| [[LL_I2C_SetSlaveAddr]] | Configure the slave address for transfer (master mode). |
| [[LL_I2C_SetTiming]] | Configure the SDA setup, hold time and the SCL high, low period. |
| [[LL_I2C_SetTransferRequest]] | Configure the transfer direction (master mode). |
| [[LL_I2C_SetTransferSize]] | Configure the number of bytes for transfer. |
| [[LL_I2C_StructInit]] | Set each @ref LL_I2C_InitTypeDef field to default value. |
| [[LL_I2C_TransmitData8]] | Write in Transmit Data Register . |

## Related
- [[I2C]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
