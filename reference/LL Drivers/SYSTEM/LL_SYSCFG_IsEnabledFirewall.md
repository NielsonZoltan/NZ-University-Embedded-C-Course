---
tags: [reference, function, ll, module-system]
status: stub
gen: d36c0011a4b0
---
# LL_SYSCFG_IsEnabledFirewall

**Check if Firewall protection is enabled or not**

```c
uint32_t LL_SYSCFG_IsEnabledFirewall(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `SYSCFG_CFGR1` `FWDIS`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
