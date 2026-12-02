---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: b4d20385e32d
---
# LL_IWDG_DisableWriteAccess

**Disable write access to IWDG_PR, IWDG_RLR and IWDG_WINR registers**

```c
void LL_IWDG_DisableWriteAccess(IWDG_TypeDef *IWDGx);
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
