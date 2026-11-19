---
tags: [reference, function, hal, module-tsc]
status: stub
gen: e3ae1ae00a81
---
# HAL_TSC_Stop_IT

**Stop the acquisition previously launched in interrupt mode.**

```c
HAL_StatusTypeDef HAL_TSC_Stop_IT(TSC_HandleTypeDef *htsc);
```

## Parameters
- `htsc`: Pointer to a TSC_HandleTypeDef structure that contains the configuration information for the specified TSC.

## Returns
HAL status

## Related
- [[HAL TSC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tsc.c`
