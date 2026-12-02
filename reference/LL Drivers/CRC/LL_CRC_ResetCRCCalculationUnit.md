---
tags: [reference, function, ll, module-crc]
status: stub
gen: c1e8b41aa5a5
---
# LL_CRC_ResetCRCCalculationUnit

**Reset the CRC calculation unit.**

```c
void LL_CRC_ResetCRCCalculationUnit(CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
None

## Notes from ST
- If Programmable Initial CRC value feature is available, also set the Data Register to the value stored in the CRC_INIT register, otherwise, reset Data Register to its default value.

## Registers it touches
- [[CRC_CR.RESET]] (`CR` `RESET`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
