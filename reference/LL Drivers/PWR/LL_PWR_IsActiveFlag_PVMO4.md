---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 0e1a04085576
---
# LL_PWR_IsActiveFlag_PVMO4

**Indicate whether VDDA voltage is below or above PVM4 threshold**

```c
uint32_t LL_PWR_IsActiveFlag_PVMO4(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_SR2.PVMO4]] (`SR2` `PVMO4`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
