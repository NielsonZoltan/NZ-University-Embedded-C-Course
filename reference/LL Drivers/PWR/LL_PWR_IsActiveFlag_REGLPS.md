---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 9ea6af21cf88
---
# LL_PWR_IsActiveFlag_REGLPS

**Indicate whether or not the low-power regulator is ready**

```c
uint32_t LL_PWR_IsActiveFlag_REGLPS(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_SR2.REGLPS]] (`SR2` `REGLPS`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
