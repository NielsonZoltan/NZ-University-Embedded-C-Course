---
tags: [reference, function, hal, module-smbus]
status: stub
gen: 5517bfcfa49a
---
# HAL_SMBUS_RegisterCallback

**Register a User SMBUS Callback To be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_SMBUS_RegisterCallback(SMBUS_HandleTypeDef *hsmbus, HAL_SMBUS_CallbackIDTypeDef CallbackID, pSMBUS_CallbackTypeDef pCallback);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_SMBUS_MASTER_TX_COMPLETE_CB_ID Master Tx Transfer completed callback ID HAL_SMBUS_MASTER_RX_COMPLETE_CB_ID Master Rx Transfer completed callback ID HAL_SMBUS_SLAVE_TX_COMPLETE_CB_ID Slave Tx Transfer completed callback ID HAL_SMBUS_SLAVE_RX_COMPLETE_CB_ID Slave Rx Transfer completed callback ID HAL_SMBUS_LISTEN_COMPLETE_CB_ID Listen Complete callback ID HAL_SMBUS_ERROR_CB_ID Error callback ID HAL_SMBUS_MSPINIT_CB_ID MspInit callback ID HAL_SMBUS_MSPDEINIT_CB_ID MspDeInit callback ID
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Notes from ST
- The HAL_SMBUS_RegisterCallback() may be called before HAL_SMBUS_Init() in HAL_SMBUS_STATE_RESET to register callbacks for HAL_SMBUS_MSPINIT_CB_ID and HAL_SMBUS_MSPDEINIT_CB_ID.

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
