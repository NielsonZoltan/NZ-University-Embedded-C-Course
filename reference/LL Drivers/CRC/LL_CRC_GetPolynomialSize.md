---
tags: [reference, function, ll, module-crc]
status: stub
gen: 97964fed897d
---
# LL_CRC_GetPolynomialSize

**Return size of the polynomial.**

```c
uint32_t LL_CRC_GetPolynomialSize(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[CRC_CR.POLYSIZE]] (`CR` `POLYSIZE`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
