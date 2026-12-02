---
tags: [reference, function, hal, module-lptim]
status: stub
gen: 2d59686cd16b
---
# HAL_LPTIM_RegisterCallback

**Register a User LPTIM callback to be used instead of the weak predefined callback**

```c
HAL_StatusTypeDef HAL_LPTIM_RegisterCallback(LPTIM_HandleTypeDef *hlptim, HAL_LPTIM_CallbackIDTypeDef CallbackID, pLPTIM_CallbackTypeDef pCallback);
```

## Parameters
- `hlptim`: LPTIM handle
- `CallbackID`: ID of the callback to be registered This parameter can be one of the following values: HAL_LPTIM_MSPINIT_CB_ID LPTIM Base Msp Init Callback ID HAL_LPTIM_MSPDEINIT_CB_ID LPTIM Base Msp DeInit Callback ID HAL_LPTIM_COMPARE_MATCH_CB_ID Compare match Callback ID HAL_LPTIM_AUTORELOAD_MATCH_CB_ID Auto-reload match Callback ID HAL_LPTIM_TRIGGER_CB_ID External trigger event detection Callback ID HAL_LPTIM_COMPARE_WRITE_CB_ID Compare register write complete Callback ID HAL_LPTIM_AUTORELOAD_WRITE_CB_ID Auto-reload register write complete Callback ID HAL_LPTIM_DIRECTION_UP_CB_ID Up-counting direction change Callback ID HAL_LPTIM_DIRECTION_DOWN_CB_ID Down-counting direction change Callback ID HAL_LPTIM_UPDATE_EVENT_CB_ID Update event detection Callback ID (when available) HAL_LPTIM_REP_COUNTER_WRITE_CB_ID Repetition counter register write complete Callback ID (when available)
- `pCallback`: pointer to the callback function

## Returns
status

## Related
- [[HAL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_lptim.c`
