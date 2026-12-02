---
tags: [reference, function, hal, module-irda]
status: stub
gen: 90fb9c5bbe91
---
# HAL_IRDA_RegisterCallback

**Register a User IRDA Callback To be used to override the weak predefined callback**

```c
HAL_StatusTypeDef HAL_IRDA_RegisterCallback(IRDA_HandleTypeDef *hirda, HAL_IRDA_CallbackIDTypeDef CallbackID, pIRDA_CallbackTypeDef pCallback);
```

## Parameters
- `hirda`: irda handle
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_IRDA_TX_HALFCOMPLETE_CB_ID Tx Half Complete Callback ID HAL_IRDA_TX_COMPLETE_CB_ID Tx Complete Callback ID HAL_IRDA_RX_HALFCOMPLETE_CB_ID Rx Half Complete Callback ID HAL_IRDA_RX_COMPLETE_CB_ID Rx Complete Callback ID HAL_IRDA_ERROR_CB_ID Error Callback ID HAL_IRDA_ABORT_COMPLETE_CB_ID Abort Complete Callback ID HAL_IRDA_ABORT_TRANSMIT_COMPLETE_CB_ID Abort Transmit Complete Callback ID HAL_IRDA_ABORT_RECEIVE_COMPLETE_CB_ID Abort Receive Complete Callback ID HAL_IRDA_MSPINIT_CB_ID MspInit Callback ID HAL_IRDA_MSPDEINIT_CB_ID MspDeInit Callback ID
- `pCallback`: pointer to the Callback function

## Returns
HAL status

## Notes from ST
- The HAL_IRDA_RegisterCallback() may be called before HAL_IRDA_Init() in HAL_IRDA_STATE_RESET to register callbacks for HAL_IRDA_MSPINIT_CB_ID and HAL_IRDA_MSPDEINIT_CB_ID

## Related
- [[HAL IRDA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_irda.c`
