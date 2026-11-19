---
tags: [reference, function, ll, module-crc]
status: stub
gen: d19238cc8ae0
---
# LL_CRC_ReadData32

**Return current CRC calculation result. 32 bits value is returned.**

```c
uint32_t LL_CRC_ReadData32(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
Current CRC calculation result as stored in CRC_DR register (32 bits).

## Registers it touches
- [[CRC_DR.DR]] (`DR` `DR`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
