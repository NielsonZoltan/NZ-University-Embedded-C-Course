---
tags: [reference, function, hal, module-usart]
status: stub
gen: 9e3f92f80ea3
---
# HAL_USART_UnRegisterCallback

**Unregister an USART Callback USART callaback is redirected to the weak predefined callback**

```c
HAL_StatusTypeDef HAL_USART_UnRegisterCallback(USART_HandleTypeDef *husart, HAL_USART_CallbackIDTypeDef CallbackID);
```

## Parameters
- `husart`: usart handle
- `CallbackID`: ID of the callback to be unregistered This parameter can be one of the following values: HAL_USART_TX_HALFCOMPLETE_CB_ID Tx Half Complete Callback ID HAL_USART_TX_COMPLETE_CB_ID Tx Complete Callback ID HAL_USART_RX_HALFCOMPLETE_CB_ID Rx Half Complete Callback ID HAL_USART_RX_COMPLETE_CB_ID Rx Complete Callback ID HAL_USART_TX_RX_COMPLETE_CB_ID Rx Complete Callback ID HAL_USART_ERROR_CB_ID Error Callback ID HAL_USART_ABORT_COMPLETE_CB_ID Abort Complete Callback ID HAL_USART_RX_FIFO_FULL_CB_ID Rx Fifo Full Callback ID HAL_USART_TX_FIFO_EMPTY_CB_ID Tx Fifo Empty Callback ID HAL_USART_MSPINIT_CB_ID MspInit Callback ID HAL_USART_MSPDEINIT_CB_ID MspDeInit Callback ID

## Returns
HAL status

## Notes from ST
- The HAL_USART_UnRegisterCallback() may be called before HAL_USART_Init() in HAL_USART_STATE_RESET to un-register callbacks for HAL_USART_MSPINIT_CB_ID and HAL_USART_MSPDEINIT_CB_ID

## Related
- [[HAL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_usart.c`
