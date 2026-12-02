---
tags: [reference, function, hal, module-pcd]
status: stub
gen: bb069bb472a7
---
# HAL_PCD_RegisterIsoOutIncpltCallback

**Register USB PCD Iso OUT incomplete Callback To be used instead of the weak HAL_PCD_ISOOUTIncompleteCallback() predefined callback**

```c
HAL_StatusTypeDef HAL_PCD_RegisterIsoOutIncpltCallback(PCD_HandleTypeDef *hpcd, pPCD_IsoOutIncpltCallbackTypeDef pCallback);
```

## Parameters
- `hpcd`: PCD handle
- `pCallback`: pointer to the USB PCD Iso OUT incomplete Callback function

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
