---
tags: [reference, function, hal, module-rcc]
status: stub
gen: f6051d094420
---
# HAL_RCC_GetHCLKFreq

**Return the HCLK frequency.**

```c
uint32_t HAL_RCC_GetHCLKFreq(void);
```

## Returns
HCLK frequency in Hz

## Notes from ST
- Each time HCLK changes, this function must be called to update the right HCLK value. Otherwise, any configuration based on this function will be incorrect.
- The SystemCoreClock CMSIS variable is used to store System Clock Frequency.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
