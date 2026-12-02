---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 19ee05c0462f
---
# LL_PWR_IsActiveFlag_PVDO

**Indicate whether VDD voltage is below or above the selected PVD threshold**

```c
uint32_t LL_PWR_IsActiveFlag_PVDO(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_SR2.PVDO]] (`SR2` `PVDO`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
