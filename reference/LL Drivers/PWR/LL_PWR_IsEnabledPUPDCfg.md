---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 233a13832ba3
---
# LL_PWR_IsEnabledPUPDCfg

**Check if pull-up and pull-down configuration is enabled**

```c
uint32_t LL_PWR_IsEnabledPUPDCfg(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_CR3.APC]] (`CR3` `APC`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
