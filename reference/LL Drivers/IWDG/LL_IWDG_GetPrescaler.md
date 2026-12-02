---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: b63bddf25f20
---
# LL_IWDG_GetPrescaler

**Get the selected prescaler of the IWDG**

```c
uint32_t LL_IWDG_GetPrescaler(const IWDG_TypeDef *IWDGx);
```

## Parameters
- `IWDGx`: IWDG Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[IWDG_PR.PR]] (`PR` `PR`)

## Related
- [[LL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_iwdg.h`
