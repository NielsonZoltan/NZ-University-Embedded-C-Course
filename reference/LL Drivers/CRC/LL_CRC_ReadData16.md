---
tags: [reference, function, ll, module-crc]
status: stub
gen: a3f4751ae8da
---
# LL_CRC_ReadData16

**Return current CRC calculation result. 16 bits value is returned.**

```c
uint16_t LL_CRC_ReadData16(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
Current CRC calculation result as stored in CRC_DR register (16 bits).

## Notes from ST
- This function is expected to be used in a 16 bits CRC polynomial size context.

## Registers it touches
- [[CRC_DR.DR]] (`DR` `DR`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
