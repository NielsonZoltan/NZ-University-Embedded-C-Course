---
tags: [reference, function, ll, module-system]
status: stub
gen: 57fed31e6d73
---
# LL_SYSCFG_DisableIT_FPU_IOC

**Disable Floating Point Unit Invalid operation Interrupt**

```c
void LL_SYSCFG_DisableIT_FPU_IOC(void);
```

## Returns
None

## Registers it touches
- `SYSCFG_CFGR1` `FPU_IE_0`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
