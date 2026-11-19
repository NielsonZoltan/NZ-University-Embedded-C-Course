---
tags: [reference, function, ll, module-system]
status: stub
gen: 58efa8865f49
---
# LL_SYSCFG_IsEnabledIT_FPU_IDC

**Check if Floating Point Unit Input denormal Interrupt source is enabled or disabled.**

```c
uint32_t LL_SYSCFG_IsEnabledIT_FPU_IDC(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `SYSCFG_CFGR1` `FPU_IE_4`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
