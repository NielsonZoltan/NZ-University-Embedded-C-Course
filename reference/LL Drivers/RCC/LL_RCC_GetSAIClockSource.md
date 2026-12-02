---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 249b917157dd
---
# LL_RCC_GetSAIClockSource

**Get SAIx clock source**

```c
uint32_t LL_RCC_GetSAIClockSource(uint32_t SAIx);
```

## Parameters
- `SAIx`: This parameter can be one of the following values: LL_RCC_SAI1_CLKSOURCE LL_RCC_SAI2_CLKSOURCE (*) (*) value not defined in all devices.

## Returns
Returned value can be one of the following values: (*) value not defined in all devices.

## Registers it touches
- [[RCC_CCIPR2]] (`CCIPR2` `SAIxSEL`)
- [[RCC_CCIPR]] (`CCIPR` `SAIxSEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
