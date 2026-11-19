---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 5547fcd1be57
---
# HAL_PCD_RegisterLpmCallback

**Register USB PCD LPM Callback To be used instead of the weak HAL_PCDEx_LPM_Callback() predefined callback**

```c
HAL_StatusTypeDef HAL_PCD_RegisterLpmCallback(PCD_HandleTypeDef *hpcd, pPCD_LpmCallbackTypeDef pCallback);
```

## Parameters
- `hpcd`: PCD handle
- `pCallback`: pointer to the USB PCD LPM Callback function

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
