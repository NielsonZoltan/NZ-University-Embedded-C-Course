---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 9b3c47032a85
---
# HAL_RCCEx_EnablePLLSAI2

**Enable PLLSAI2.**

```c
HAL_StatusTypeDef HAL_RCCEx_EnablePLLSAI2(RCC_PLLSAI2InitTypeDef *PLLSAI2Init);
```

## Parameters
- `PLLSAI2Init`: pointer to an RCC_PLLSAI2InitTypeDef structure that contains the configuration information for the PLLSAI2

## Returns
HAL status

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
