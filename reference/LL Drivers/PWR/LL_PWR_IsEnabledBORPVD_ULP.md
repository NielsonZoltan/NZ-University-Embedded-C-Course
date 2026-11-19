---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 2a8cc39c0194
---
# LL_PWR_IsEnabledBORPVD_ULP

**Check if Ultra Low Power BORL, BORH and PVD for STOP2 and Standby modes is enabled**

```c
uint32_t LL_PWR_IsEnabledBORPVD_ULP(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_CR3.ENULP]] (`CR3` `ENULP`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
