---
tags: [reference, function, hal, module-rcc]
status: stub
gen: aac93921ba51
---
# HAL_RCC_GetPCLK2Freq

**Return the PCLK2 frequency.**

```c
uint32_t HAL_RCC_GetPCLK2Freq(void);
```

## Returns
PCLK2 frequency in Hz

## Notes from ST
- Each time PCLK2 changes, this function must be called to update the right PCLK2 value. Otherwise, any configuration based on this function will be incorrect.

## Related
- [[HAL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_rcc.c`
