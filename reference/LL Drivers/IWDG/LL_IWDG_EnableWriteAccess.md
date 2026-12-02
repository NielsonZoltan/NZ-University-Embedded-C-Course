---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: 717d39c433be
---
# LL_IWDG_EnableWriteAccess

**Enable write access to IWDG_PR, IWDG_RLR and IWDG_WINR registers**

```c
void LL_IWDG_EnableWriteAccess(IWDG_TypeDef *IWDGx);
```

## Parameters
- `IWDGx`: IWDG Instance

## Returns
None

## Registers it touches
- [[IWDG_KR.KEY]] (`KR` `KEY`)

## Related
- [[LL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_iwdg.h`
