---
tags: [reference, function, ll, module-cortex]
status: stub
gen: 1cf67ffaa467
---
# LL_CPUID_GetVariant

**Get Variant number (The r value in the rnpn product revision identifier)**

```c
uint32_t LL_CPUID_GetVariant(void);
```

## Returns
Value between 0 and 255 (0x0: revision 0)

## Registers it touches
- `SCB_CPUID` `VARIANT`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
