---
tags: [reference, function, ll, module-system]
status: stub
gen: a4beac9fe809
---
# LL_SYSCFG_EnableIT_FPU_IDC

**Enable Floating Point Unit Input denormal Interrupt**

```c
void LL_SYSCFG_EnableIT_FPU_IDC(void);
```

## Returns
None

## Registers it touches
- `SYSCFG_CFGR1` `FPU_IE_4`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
