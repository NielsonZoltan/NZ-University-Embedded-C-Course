---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 6a80f2407707
---
# HAL_RCCEx_EnablePLLSAI1

**Enable PLLSAI1.**

```c
HAL_StatusTypeDef HAL_RCCEx_EnablePLLSAI1(RCC_PLLSAI1InitTypeDef *PLLSAI1Init);
```

## Parameters
- `PLLSAI1Init`: pointer to an RCC_PLLSAI1InitTypeDef structure that contains the configuration information for the PLLSAI1

## Returns
HAL status

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc_ex.c`
