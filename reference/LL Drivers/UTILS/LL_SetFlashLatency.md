---
tags: [reference, function, ll, module-utils]
status: stub
gen: 5a4706d7b831
---
# LL_SetFlashLatency

**Update number of Flash wait states in line with new frequency and current voltage range.**

```c
ErrorStatus LL_SetFlashLatency(uint32_t HCLKFrequency);
```

## Parameters
- `HCLKFrequency`: HCLK frequency

## Returns
An ErrorStatus enumeration value: - SUCCESS: Latency has been modified - ERROR: Latency cannot be modified

## Related
- [[LL UTILS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_utils.c`
