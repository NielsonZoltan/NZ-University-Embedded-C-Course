---
tags: [reference, function, ll, module-crc]
status: stub
gen: f0f29d8a3bf7
---
# LL_CRC_SetPolynomialSize

**Configure size of the polynomial.**

```c
void LL_CRC_SetPolynomialSize(CRC_TypeDef *CRCx, uint32_t PolySize);
```

## Parameters
- `CRCx`: CRC Instance
- `PolySize`: This parameter can be one of the following values: LL_CRC_POLYLENGTH_32B LL_CRC_POLYLENGTH_16B LL_CRC_POLYLENGTH_8B LL_CRC_POLYLENGTH_7B

## Returns
None

## Registers it touches
- [[CRC_CR.POLYSIZE]] (`CR` `POLYSIZE`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
