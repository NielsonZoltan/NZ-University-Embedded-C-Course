---
tags: [reference, function, hal, module-pcd]
status: stub
gen: 5a4790176af7
---
# HAL_PCD_UnRegisterIsoOutIncpltCallback

**Unregister the USB PCD Iso OUT incomplete Callback USB PCD Iso OUT incomplete Callback is redirected to the weak HAL_PCD_ISOOUTIncompleteCallback() predefined callback**

```c
HAL_StatusTypeDef HAL_PCD_UnRegisterIsoOutIncpltCallback(PCD_HandleTypeDef *hpcd);
```

## Parameters
- `hpcd`: PCD handle

## Returns
HAL status

## Related
- [[HAL PCD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pcd.c`
