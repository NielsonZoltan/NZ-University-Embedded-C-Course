---
tags: [reference, function, hal, module-irda]
status: stub
gen: 11b7714fb041
---
# HAL_IRDA_UnRegisterCallback

**Unregister an IRDA callback IRDA callback is redirected to the weak predefined callback**

```c
HAL_StatusTypeDef HAL_IRDA_UnRegisterCallback(IRDA_HandleTypeDef *hirda, HAL_IRDA_CallbackIDTypeDef CallbackID);
```

## Parameters
- `hirda`: irda handle
- `CallbackID`: ID of the callback to be unregistered This parameter can be one of the following values: HAL_IRDA_TX_HALFCOMPLETE_CB_ID Tx Half Complete Callback ID HAL_IRDA_TX_COMPLETE_CB_ID Tx Complete Callback ID HAL_IRDA_RX_HALFCOMPLETE_CB_ID Rx Half Complete Callback ID HAL_IRDA_RX_COMPLETE_CB_ID Rx Complete Callback ID HAL_IRDA_ERROR_CB_ID Error Callback ID HAL_IRDA_ABORT_COMPLETE_CB_ID Abort Complete Callback ID HAL_IRDA_ABORT_TRANSMIT_COMPLETE_CB_ID Abort Transmit Complete Callback ID HAL_IRDA_ABORT_RECEIVE_COMPLETE_CB_ID Abort Receive Complete Callback ID HAL_IRDA_MSPINIT_CB_ID MspInit Callback ID HAL_IRDA_MSPDEINIT_CB_ID MspDeInit Callback ID

## Returns
HAL status

## Notes from ST
- The HAL_IRDA_UnRegisterCallback() may be called before HAL_IRDA_Init() in HAL_IRDA_STATE_RESET to un-register callbacks for HAL_IRDA_MSPINIT_CB_ID and HAL_IRDA_MSPDEINIT_CB_ID

## Related
- [[HAL IRDA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_irda.c`
