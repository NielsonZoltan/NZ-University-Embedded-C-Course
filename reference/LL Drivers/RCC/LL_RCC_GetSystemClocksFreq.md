---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 395df6cb070b
---
# LL_RCC_GetSystemClocksFreq

**Return the frequencies of different on chip clocks; System, AHB, APB1 and APB2 buses clocks**

```c
void LL_RCC_GetSystemClocksFreq(LL_RCC_ClocksTypeDef *RCC_Clocks);
```

## Parameters
- `RCC_Clocks`: pointer to a @ref LL_RCC_ClocksTypeDef structure which will hold the clocks frequencies

## Returns
None

## Notes from ST
- Each time SYSCLK, HCLK, PCLK1 and/or PCLK2 clock changes, this function must be called to update structure fields. Otherwise, any configuration based on this function will be incorrect.

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.c`
