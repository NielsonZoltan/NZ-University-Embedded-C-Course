---
tags: [reference, function, hal, module-tsc]
status: stub
gen: 328f5d3f702c
---
# HAL_TSC_IRQHandler

**Handle TSC interrupt request.**

```c
void HAL_TSC_IRQHandler(TSC_HandleTypeDef *htsc);
```

## Parameters
- `htsc`: Pointer to a TSC_HandleTypeDef structure that contains the configuration information for the specified TSC.

## Returns
None

## Related
- [[HAL TSC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_tsc.c`
