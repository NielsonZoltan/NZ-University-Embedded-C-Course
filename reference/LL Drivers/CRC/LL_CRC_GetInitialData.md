---
tags: [reference, function, ll, module-crc]
status: stub
gen: cfa381fcd2f6
---
# LL_CRC_GetInitialData

**Return current Initial CRC value.**

```c
uint32_t LL_CRC_GetInitialData(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
Value programmed in Programmable initial CRC value register

## Notes from ST
- If the CRC size is less than 32 bits, the least significant bits are used to read the correct value

## Registers it touches
- [[CRC_INIT]] (`INIT` `INIT`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
