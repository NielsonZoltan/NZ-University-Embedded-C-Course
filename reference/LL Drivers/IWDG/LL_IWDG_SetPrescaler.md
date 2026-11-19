---
tags: [reference, function, ll, module-iwdg]
status: stub
gen: 667358b67e64
---
# LL_IWDG_SetPrescaler

**Select the prescaler of the IWDG**

```c
void LL_IWDG_SetPrescaler(IWDG_TypeDef *IWDGx, uint32_t Prescaler);
```

## Parameters
- `IWDGx`: IWDG Instance
- `Prescaler`: This parameter can be one of the following values: LL_IWDG_PRESCALER_4 LL_IWDG_PRESCALER_8 LL_IWDG_PRESCALER_16 LL_IWDG_PRESCALER_32 LL_IWDG_PRESCALER_64 LL_IWDG_PRESCALER_128 LL_IWDG_PRESCALER_256

## Returns
None

## Registers it touches
- [[IWDG_PR.PR]] (`PR` `PR`)

## Related
- [[LL IWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_iwdg.h`
