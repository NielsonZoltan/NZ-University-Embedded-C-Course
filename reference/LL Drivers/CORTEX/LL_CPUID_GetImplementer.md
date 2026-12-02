---
tags: [reference, function, ll, module-cortex]
status: stub
gen: b914c4c7ce72
---
# LL_CPUID_GetImplementer

**Get Implementer code**

```c
uint32_t LL_CPUID_GetImplementer(void);
```

## Returns
Value should be equal to 0x41 for ARM

## Registers it touches
- `SCB_CPUID` `IMPLEMENTER`

## Related
- [[LL CORTEX Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_cortex.h`
