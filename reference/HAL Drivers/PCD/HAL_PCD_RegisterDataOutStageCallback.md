---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 0206aba6e900
---
# HAL_PCD_RegisterDataOutStageCallback

**Register USB PCD Data OUT Stage Callback To be used instead of the weak HAL_PCD_DataOutStageCallback() predefined callback**

```c
HAL_StatusTypeDef HAL_PCD_RegisterDataOutStageCallback(PCD_HandleTypeDef *hpcd, pPCD_DataOutStageCallbackTypeDef pCallback);
```

## Parameters
- `hpcd`: PCD handle
- `pCallback`: pointer to the USB PCD Data OUT Stage Callback function

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
