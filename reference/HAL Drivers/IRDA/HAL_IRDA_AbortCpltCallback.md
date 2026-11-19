---
tags: [reference, function, hal, module-irda]
status: stub
gen: d99b23542488
---
# HAL_IRDA_AbortCpltCallback

**IRDA Abort Complete callback.**

```c
void HAL_IRDA_AbortCpltCallback(IRDA_HandleTypeDef *hirda);
```

## Parameters
- `hirda`: Pointer to a IRDA_HandleTypeDef structure that contains the configuration information for the specified IRDA module.

## Returns
None

## Related
- [[HAL IRDA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_irda.c`
