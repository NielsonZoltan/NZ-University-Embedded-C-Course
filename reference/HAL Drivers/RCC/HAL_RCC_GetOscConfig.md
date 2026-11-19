---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 4b581746223f
---
# HAL_RCC_GetOscConfig

**Configure the RCC_OscInitStruct according to the internal RCC configuration registers.**

```c
void HAL_RCC_GetOscConfig(RCC_OscInitTypeDef *RCC_OscInitStruct);
```

## Parameters
- `RCC_OscInitStruct`: pointer to an RCC_OscInitTypeDef structure that will be configured.

## Returns
None

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
