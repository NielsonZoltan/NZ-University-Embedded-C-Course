---
tags: [reference, function, hal, module-cortex]
status: stub
gen: bc0f570ab03e
---
# HAL_SYSTICK_CLKSourceConfig

**Configure the SysTick clock source.**

```c
void HAL_SYSTICK_CLKSourceConfig(uint32_t CLKSource);
```

## Parameters
- `CLKSource`: : specifies the SysTick clock source. This parameter can be one of the following values: SYSTICK_CLKSOURCE_HCLK_DIV8: AHB clock divided by 8 selected as SysTick clock source. SYSTICK_CLKSOURCE_HCLK: AHB clock selected as SysTick clock source.

## Returns
None

## Related
- [[HAL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_cortex.c`
