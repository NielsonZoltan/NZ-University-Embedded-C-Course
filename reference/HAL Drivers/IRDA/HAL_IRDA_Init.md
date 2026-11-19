---
tags: [reference, function, hal, module-irda]
status: stub
gen: c1528d2742e7
---
# HAL_IRDA_Init

**Initialize the IRDA mode according to the specified parameters in the IRDA_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_IRDA_Init(IRDA_HandleTypeDef *hirda);
```

## Parameters
- `hirda`: Pointer to a IRDA_HandleTypeDef structure that contains the configuration information for the specified IRDA module.

## Returns
HAL status

## Related
- [[HAL IRDA Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_irda.c`
