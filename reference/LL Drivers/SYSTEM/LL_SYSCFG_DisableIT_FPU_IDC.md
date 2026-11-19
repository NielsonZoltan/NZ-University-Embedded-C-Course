---
tags: [reference, function, ll, module-system]
status: stub
gen: 28cf02e0d420
---
# LL_SYSCFG_DisableIT_FPU_IDC

**Disable Floating Point Unit Input denormal Interrupt**

```c
void LL_SYSCFG_DisableIT_FPU_IDC(void);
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
