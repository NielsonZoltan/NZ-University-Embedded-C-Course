---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 19119df53636
---
# LL_PWR_IsEnabledBatteryCharging

**Check if battery charging is enabled**

```c
uint32_t LL_PWR_IsEnabledBatteryCharging(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_CR4.VBE]] (`CR4` `VBE`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
