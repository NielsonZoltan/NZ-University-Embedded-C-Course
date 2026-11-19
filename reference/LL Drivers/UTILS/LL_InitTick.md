---
tags: [reference, function, ll, module-utils]
status: stub
gen: f19f0e1f0db3
---
# LL_InitTick

**This function configures the Cortex-M SysTick source of the time base.**

```c
void LL_InitTick(uint32_t HCLKFrequency, uint32_t Ticks);
```

## Parameters
- `HCLKFrequency`: HCLK frequency in Hz (can be calculated thanks to RCC helper macro)
- `Ticks`: Frequency of Ticks (Hz)

## Returns
None

## Notes from ST
- When a RTOS is used, it is recommended to avoid changing the SysTick configuration by calling this function, for a delay use rather osDelay RTOS service.

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.h`
