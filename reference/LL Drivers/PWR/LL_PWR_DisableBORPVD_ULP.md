---
tags: [reference, function, ll, module-pwr]
status: stub
gen: cf6c40427aad
---
# LL_PWR_DisableBORPVD_ULP

**Disable Ultra Low Power BORL, BORH and PVD for STOP2 and Standby modes**

```c
void LL_PWR_DisableBORPVD_ULP(void);
```

## Returns
None

## Registers it touches
- [[PWR_CR3.ENULP]] (`CR3` `ENULP`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
