---
tags: [reference, function, ll, module-lptim]
status: stub
gen: 3e345cbca0b5
---
# LL_LPTIM_DisableIT_CMPOK

**Disable compare register write completed interrupt (CMPOKIE).**

```c
void LL_LPTIM_DisableIT_CMPOK(LPTIM_TypeDef *LPTIMx);
```

## Parameters
- `LPTIMx`: Low-Power Timer instance

## Returns
None

## Registers it touches
- [[LPTIM1_IER.CMPOKIE]] (`IER` `CMPOKIE`)

## Related
- [[LL LPTIM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_lptim.h`
