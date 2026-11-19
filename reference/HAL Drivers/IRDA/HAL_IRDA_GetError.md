---
tags: [reference, function, hal, module-irda]
status: stub
gen: 20ab8bcb21ba
---
# HAL_IRDA_GetError

**Return the IRDA handle error code.**

```c
uint32_t HAL_IRDA_GetError(const IRDA_HandleTypeDef *hirda);
```

## Parameters
- `hirda`: Pointer to a IRDA_HandleTypeDef structure that contains the configuration information for the specified IRDA module.

## Returns
IRDA Error Code

## Related
- [[HAL IRDA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_irda.c`
