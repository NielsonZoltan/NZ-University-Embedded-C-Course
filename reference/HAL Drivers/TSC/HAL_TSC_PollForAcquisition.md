---
tags: [reference, function, hal, module-tsc]
status: stub
gen: e355e8a25233
---
# HAL_TSC_PollForAcquisition

**Start acquisition and wait until completion.**

```c
HAL_StatusTypeDef HAL_TSC_PollForAcquisition(TSC_HandleTypeDef *htsc);
```

## Parameters
- `htsc`: Pointer to a TSC_HandleTypeDef structure that contains the configuration information for the specified TSC.

## Returns
HAL state

## Notes from ST
- There is no need of a timeout parameter as the max count error is already managed by the TSC peripheral.

## Related
- [[HAL TSC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tsc.c`
