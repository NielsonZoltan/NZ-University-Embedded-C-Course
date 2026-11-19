---
tags: [reference, function, ll, module-utils]
status: stub
gen: 559236281f53
---
# LL_Init1msTick

**This function configures the Cortex-M SysTick source to have 1ms time base.**

```c
void LL_Init1msTick(uint32_t HCLKFrequency);
```

## Parameters
- `HCLKFrequency`: HCLK frequency in Hz

## Returns
None

## Notes from ST
- When a RTOS is used, it is recommended to avoid changing the Systick configuration by calling this function, for a delay use rather osDelay RTOS service.
- HCLK frequency can be calculated thanks to RCC helper macro or function @ref LL_RCC_GetSystemClocksFreq

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.c`
