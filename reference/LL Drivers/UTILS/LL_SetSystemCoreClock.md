---
tags: [reference, function, ll, module-utils]
status: stub
gen: 94ca530e39ba
---
# LL_SetSystemCoreClock

**This function sets directly SystemCoreClock CMSIS variable.**

```c
void LL_SetSystemCoreClock(uint32_t HCLKFrequency);
```

## Parameters
- `HCLKFrequency`: HCLK frequency in Hz (can be calculated thanks to RCC helper macro)

## Returns
None

## Notes from ST
- Variable can be calculated also through SystemCoreClockUpdate function.

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.c`
