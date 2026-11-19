---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 4d81da539bf5
---
# LL_PWR_IsActiveFlag_PVMO2

**Indicate whether VDDIO2 voltage is below or above PVM2 threshold**

```c
uint32_t LL_PWR_IsActiveFlag_PVMO2(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_SR2]] (`SR2` `PVMO2`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
