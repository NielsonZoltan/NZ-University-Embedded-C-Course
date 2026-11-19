---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 447fe00a00f5
---
# LL_I2C_HandleTransfer

**Handles I2Cx communication when starting transfer or during transfer (TC or TCR flag are set).**

```c
void LL_I2C_HandleTransfer(I2C_TypeDef *I2Cx, uint32_t SlaveAddr, uint32_t SlaveAddrSize, uint32_t TransferSize, uint32_t EndMode, uint32_t Request);
```

## Parameters
- `I2Cx`: I2C Instance.
- `SlaveAddr`: Specifies the slave address to be programmed.
- `SlaveAddrSize`: This parameter can be one of the following values: LL_I2C_ADDRSLAVE_7BIT LL_I2C_ADDRSLAVE_10BIT
- `TransferSize`: Specifies the number of bytes to be programmed. This parameter must be a value between Min_Data=0 and Max_Data=255.
- `EndMode`: This parameter can be one of the following values: LL_I2C_MODE_RELOAD LL_I2C_MODE_AUTOEND LL_I2C_MODE_SOFTEND LL_I2C_MODE_SMBUS_RELOAD LL_I2C_MODE_SMBUS_AUTOEND_NO_PEC LL_I2C_MODE_SMBUS_SOFTEND_NO_PEC LL_I2C_MODE_SMBUS_AUTOEND_WITH_PEC LL_I2C_MODE_SMBUS_SOFTEND_WITH_PEC
- `Request`: This parameter can be one of the following values: LL_I2C_GENERATE_NOSTARTSTOP LL_I2C_GENERATE_STOP LL_I2C_GENERATE_START_READ LL_I2C_GENERATE_START_WRITE LL_I2C_GENERATE_RESTART_7BIT_READ LL_I2C_GENERATE_RESTART_7BIT_WRITE LL_I2C_GENERATE_RESTART_10BIT_READ LL_I2C_GENERATE_RESTART_10BIT_WRITE

## Returns
None

## Registers it touches
- [[I2C1_CR2.HEAD10R]] (`CR2` `HEAD10R`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
