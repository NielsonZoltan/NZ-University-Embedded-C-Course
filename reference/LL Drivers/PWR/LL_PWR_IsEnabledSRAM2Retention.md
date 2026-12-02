---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 30d1ca8cc629
---
# LL_PWR_IsEnabledSRAM2Retention

**Check if SRAM2 full content retention in Standby mode is enabled**

```c
uint32_t LL_PWR_IsEnabledSRAM2Retention(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_CR3.RRS]] (`CR3` `RRS`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
