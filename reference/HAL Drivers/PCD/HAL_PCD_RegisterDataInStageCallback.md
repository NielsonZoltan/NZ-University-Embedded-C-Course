---
tags: [reference, function, hal, module-pcd]
status: stub
gen: a9e23df8f2ba
---
# HAL_PCD_RegisterDataInStageCallback

**Register USB PCD Data IN Stage Callback To be used instead of the weak HAL_PCD_DataInStageCallback() predefined callback**

```c
HAL_StatusTypeDef HAL_PCD_RegisterDataInStageCallback(PCD_HandleTypeDef *hpcd, pPCD_DataInStageCallbackTypeDef pCallback);
```

## Parameters
- `hpcd`: PCD handle
- `pCallback`: pointer to the USB PCD Data IN Stage Callback function

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
