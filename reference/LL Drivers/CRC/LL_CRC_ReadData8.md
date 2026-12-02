---
tags: [reference, function, ll, module-crc]
status: stub
gen: fb60888e3099
---
# LL_CRC_ReadData8

**Return current CRC calculation result. 8 bits value is returned.**

```c
uint8_t LL_CRC_ReadData8(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
Current CRC calculation result as stored in CRC_DR register (8 bits).

## Notes from ST
- This function is expected to be used in a 8 bits CRC polynomial size context.

## Registers it touches
- [[CRC_DR.DR]] (`DR` `DR`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
