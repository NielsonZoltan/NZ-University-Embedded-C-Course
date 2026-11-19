---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 262f058eb9de
---
# LL_PWR_IsEnabledLowPowerRunMode

**Check if the regulator is in low-power mode**

```c
uint32_t LL_PWR_IsEnabledLowPowerRunMode(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_CR1.LPR]] (`CR1` `LPR`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
