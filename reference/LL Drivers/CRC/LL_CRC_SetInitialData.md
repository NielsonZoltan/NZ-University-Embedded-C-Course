---
tags: [reference, function, ll, module-crc]
status: stub
gen: e2bde4befeb4
---
# LL_CRC_SetInitialData

**Initialize the Programmable initial CRC value.**

```c
void LL_CRC_SetInitialData(CRC_TypeDef *CRCx, uint32_t InitCrc);
```

## Parameters
- `CRCx`: CRC Instance
- `InitCrc`: Value to be programmed in Programmable initial CRC value register

## Returns
None

## Notes from ST
- If the CRC size is less than 32 bits, the least significant bits are used to write the correct value
- LL_CRC_DEFAULT_CRC_INITVALUE could be used as value for InitCrc parameter.

## Registers it touches
- [[CRC_INIT]] (`INIT` `INIT`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
