---
tags: [reference, function, ll, module-cortex]
status: stub
gen: b331449475fa
---
# LL_CPUID_GetRevision

**Get Revision number (The p value in the rnpn product revision identifier, indicates patch release)**

```c
uint32_t LL_CPUID_GetRevision(void);
```

## Returns
Value between 0 and 255 (0x1: patch 1)

## Registers it touches
- `SCB_CPUID` `REVISION`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
