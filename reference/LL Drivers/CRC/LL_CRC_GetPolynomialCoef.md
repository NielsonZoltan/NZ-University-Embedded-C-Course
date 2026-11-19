---
tags: [reference, function, ll, module-crc]
status: stub
gen: cb82765ce21b
---
# LL_CRC_GetPolynomialCoef

**Return current Programmable polynomial value**

```c
uint32_t LL_CRC_GetPolynomialCoef(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
Value programmed in Programmable Polynomial value register

## Notes from ST
- Please check Reference Manual and existing Errata Sheets, regarding possible limitations for Polynomial values usage. For example, for a polynomial of degree 7, X^7 + X^6 + X^5 + X^2 + 1 is written 0x65

## Registers it touches
- [[CRC_POL]] (`POL` `POL`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
