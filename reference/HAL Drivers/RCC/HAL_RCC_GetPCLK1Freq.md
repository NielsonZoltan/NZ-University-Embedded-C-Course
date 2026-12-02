---
tags: [reference, function, hal, module-rcc]
status: stub
gen: 9f01cea19d80
---
# HAL_RCC_GetPCLK1Freq

**Return the PCLK1 frequency.**

```c
uint32_t HAL_RCC_GetPCLK1Freq(void);
```

## Returns
PCLK1 frequency in Hz

## Notes from ST
- Each time PCLK1 changes, this function must be called to update the right PCLK1 value. Otherwise, any configuration based on this function will be incorrect.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
