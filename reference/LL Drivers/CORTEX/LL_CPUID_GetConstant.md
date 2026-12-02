---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 013ae2608d32
---
# LL_CPUID_GetConstant

**Get Constant number**

```c
uint32_t LL_CPUID_GetConstant(void);
```

## Returns
Value should be equal to 0xF for Cortex-M4 devices

## Registers it touches
- `SCB_CPUID` `ARCHITECTURE`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
