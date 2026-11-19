---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 78765389b8c7
---
# LL_SYSTICK_SetClkSource

**Configures the SysTick clock source**

```c
void LL_SYSTICK_SetClkSource(uint32_t Source);
```

## Parameters
- `Source`: This parameter can be one of the following values: LL_SYSTICK_CLKSOURCE_HCLK_DIV8 LL_SYSTICK_CLKSOURCE_HCLK

## Returns
None

## Registers it touches
- `STK_CTRL` `CLKSOURCE`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
