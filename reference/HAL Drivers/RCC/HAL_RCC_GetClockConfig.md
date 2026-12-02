---
tags: [reference, function, hal, module-rcc]
status: stub
gen: cd50cef13d7e
---
# HAL_RCC_GetClockConfig

**Configure the RCC_ClkInitStruct according to the internal RCC configuration registers.**

```c
void HAL_RCC_GetClockConfig(RCC_ClkInitTypeDef *RCC_ClkInitStruct, uint32_t *pFLatency);
```

## Parameters
- `RCC_ClkInitStruct`: pointer to an RCC_ClkInitTypeDef structure that will be configured.
- `pFLatency`: Pointer on the Flash Latency.

## Returns
None

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
