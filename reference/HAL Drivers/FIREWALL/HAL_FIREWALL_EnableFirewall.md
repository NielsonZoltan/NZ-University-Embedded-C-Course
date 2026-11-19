---
tags: [reference, function, hal, module-firewall]
status: stub
gen: 5c76ae5e53f2
---
# HAL_FIREWALL_EnableFirewall

**Enable FIREWALL.**

```c
void HAL_FIREWALL_EnableFirewall(void);
```

## Returns
None

## Notes from ST
- Firewall is enabled in clearing FWDIS bit of SYSCFG CFGR1 register. Once enabled, the Firewall cannot be disabled by software. Only a system reset can set again FWDIS bit.

## Related
- [[HAL FIREWALL Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_firewall.c`
