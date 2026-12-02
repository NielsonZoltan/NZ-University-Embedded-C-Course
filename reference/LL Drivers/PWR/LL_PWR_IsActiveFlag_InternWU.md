---
tags: [reference, function, ll, module-pwr]
status: stub
gen: e409ce6637eb
---
# LL_PWR_IsActiveFlag_InternWU

**Get Internal Wake-up line Flag**

```c
uint32_t LL_PWR_IsActiveFlag_InternWU(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_SR1.WUFI]] (`SR1` `WUFI`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
