---
tags: [reference, function, hal, module-tsc]
status: stub
gen: 472a8f0a404e
---
# HAL_TSC_IODischarge

**Discharge TSC IOs.**

```c
HAL_StatusTypeDef HAL_TSC_IODischarge(TSC_HandleTypeDef *htsc, FunctionalState choice);
```

## Parameters
- `htsc`: Pointer to a TSC_HandleTypeDef structure that contains the configuration information for the specified TSC.
- `choice`: This parameter can be set to ENABLE or DISABLE.

## Returns
HAL status

## Related
- [[HAL TSC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tsc.c`
