---
tags: [reference, function, ll, module-rcc]
status: stub
gen: c2eac5de592b
---
# LL_RCC_MSI_SetRangeAfterStandby

**Configure MSI range used after standby**

```c
void LL_RCC_MSI_SetRangeAfterStandby(uint32_t Range);
```

## Parameters
- `Range`: This parameter can be one of the following values: LL_RCC_MSISRANGE_4 LL_RCC_MSISRANGE_5 LL_RCC_MSISRANGE_6 LL_RCC_MSISRANGE_7

## Returns
None

## Registers it touches
- [[RCC_CSR.MSISRANGE]] (`CSR` `MSISRANGE`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
