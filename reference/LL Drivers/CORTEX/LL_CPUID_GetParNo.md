---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 7498b6c9f550
---
# LL_CPUID_GetParNo

**Get Part number**

```c
uint32_t LL_CPUID_GetParNo(void);
```

## Returns
Value should be equal to 0xC24 for Cortex-M4

## Registers it touches
- `SCB_CPUID` `PARTNO`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
