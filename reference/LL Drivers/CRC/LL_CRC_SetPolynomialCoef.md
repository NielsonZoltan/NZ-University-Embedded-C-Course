---
tags: [reference, function, ll, module-crc]
status: stub
gen: b64170dba9a4
---
# LL_CRC_SetPolynomialCoef

**Initialize the Programmable polynomial value (coefficients of the polynomial to be used for CRC calculation).**

```c
void LL_CRC_SetPolynomialCoef(CRC_TypeDef *CRCx, uint32_t PolynomCoef);
```

## Parameters
- `CRCx`: CRC Instance
- `PolynomCoef`: Value to be programmed in Programmable Polynomial value register

## Returns
None

## Notes from ST
- LL_CRC_DEFAULT_CRC32_POLY could be used as value for PolynomCoef parameter.
- Please check Reference Manual and existing Errata Sheets, regarding possible limitations for Polynomial values usage. For example, for a polynomial of degree 7, X^7 + X^6 + X^5 + X^2 + 1 is written 0x65

## Registers it touches
- [[CRC_POL]] (`POL` `POL`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
