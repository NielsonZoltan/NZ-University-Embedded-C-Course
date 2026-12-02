---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: dcfc8c599c30
---
# LL_IWDG_ReloadCounter

**Reloads IWDG counter with value defined in the reload register**

```c
void LL_IWDG_ReloadCounter(IWDG_TypeDef *IWDGx);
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
