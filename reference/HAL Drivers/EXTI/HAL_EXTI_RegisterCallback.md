---
tags: [reference, function, hal, module-exti]
status: stub
gen: 1934e2e37be6
---
# HAL_EXTI_RegisterCallback

**Register callback for a dedicated Exti line.**

```c
HAL_StatusTypeDef HAL_EXTI_RegisterCallback(EXTI_HandleTypeDef *hexti, EXTI_CallbackIDTypeDef CallbackID, void (*pPendingCbfn);
```

## Parameters
- `hexti`: Exti handle.
- `CallbackID`: User callback identifier. This parameter can be one of @arg @ref EXTI_CallbackIDTypeDef values.
- `pPendingCbfn`: function pointer to be stored as callback.

## Returns
HAL Status.

## Related
- [[HAL EXTI Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_exti.c`
