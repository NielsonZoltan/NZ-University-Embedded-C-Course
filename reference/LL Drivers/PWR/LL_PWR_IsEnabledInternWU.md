---
tags: [reference, function, ll, module-pwr]
status: stub
gen: eea8598d8bfe
---
# LL_PWR_IsEnabledInternWU

**Check if Internal Wake-up line is enabled**

```c
uint32_t LL_PWR_IsEnabledInternWU(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_CR3]] (`CR3` `EIWF`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
