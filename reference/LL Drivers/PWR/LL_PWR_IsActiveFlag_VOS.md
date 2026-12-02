---
tags: [reference, function, ll, module-pwr]
status: stub
gen: c0bee5d89b41
---
# LL_PWR_IsActiveFlag_VOS

**Indicate whether the regulator is ready in the selected voltage range or if its output voltage is still changing to the required voltage level**

```c
uint32_t LL_PWR_IsActiveFlag_VOS(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_SR2.VOSF]] (`SR2` `VOSF`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
