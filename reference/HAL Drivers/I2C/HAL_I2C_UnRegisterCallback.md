---
tags: [reference, function, hal, module-i2c]
status: stub
gen: 6c7152677053
---
# HAL_I2C_UnRegisterCallback

**Unregister an I2C Callback I2C callback is redirected to the weak predefined callback**

```c
HAL_StatusTypeDef HAL_I2C_UnRegisterCallback(I2C_HandleTypeDef *hi2c, HAL_I2C_CallbackIDTypeDef CallbackID);
```

## Parameters
- `hi2c`: Pointer to a I2C_HandleTypeDef structure that contains the configuration information for the specified I2C.
- `CallbackID`: ID of the callback to be unregistered This parameter can be one of the following values: This parameter can be one of the following values: HAL_I2C_MASTER_TX_COMPLETE_CB_ID Master Tx Transfer completed callback ID HAL_I2C_MASTER_RX_COMPLETE_CB_ID Master Rx Transfer completed callback ID HAL_I2C_SLAVE_TX_COMPLETE_CB_ID Slave Tx Transfer completed callback ID HAL_I2C_SLAVE_RX_COMPLETE_CB_ID Slave Rx Transfer completed callback ID HAL_I2C_LISTEN_COMPLETE_CB_ID Listen Complete callback ID HAL_I2C_MEM_TX_COMPLETE_CB_ID Memory Tx Transfer callback ID HAL_I2C_MEM_RX_COMPLETE_CB_ID Memory Rx Transfer completed callback ID HAL_I2C_ERROR_CB_ID Error callback ID HAL_I2C_ABORT_CB_ID Abort callback ID HAL_I2C_MSPINIT_CB_ID MspInit callback ID HAL_I2C_MSPDEINIT_CB_ID MspDeInit callback ID

## Returns
HAL status

## Notes from ST
- The HAL_I2C_UnRegisterCallback() may be called before HAL_I2C_Init() in HAL_I2C_STATE_RESET to un-register callbacks for HAL_I2C_MSPINIT_CB_ID and HAL_I2C_MSPDEINIT_CB_ID.

## Related
- [[HAL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_i2c.c`
