---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 3749e4699de8
---
# HAL_PCD_RegisterIsoInIncpltCallback

**Register USB PCD Iso IN incomplete Callback To be used instead of the weak HAL_PCD_ISOINIncompleteCallback() predefined callback**

```c
HAL_StatusTypeDef HAL_PCD_RegisterIsoInIncpltCallback(PCD_HandleTypeDef *hpcd, pPCD_IsoInIncpltCallbackTypeDef pCallback);
```

## Parameters
- `hpcd`: PCD handle
- `pCallback`: pointer to the USB PCD Iso IN incomplete Callback function

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
