---
tags: [reference, function, ll, module-pwr]
status: stub
gen: a95e3d3e8343
---
# LL_PWR_IsEnabledDSIPullDown

**Check if pull-down activation on DSI pins is enabled**

```c
uint32_t LL_PWR_IsEnabledDSIPullDown(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_CR3]] (`CR3` `DSIPDEN`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
