---
tags: [reference, function, ll, module-crc]
status: stub
gen: e90d7653464c
---
# LL_CRC_FeedData16

**Write given 16-bit data to the CRC calculator**

```c
void LL_CRC_FeedData16(CRC_TypeDef *CRCx, uint16_t InData);
```

## Parameters
- `CRCx`: CRC Instance
- `InData`: 16 bit value to be provided to CRC calculator between between Min_Data=0 and Max_Data=0xFFFF

## Returns
None

## Registers it touches
- [[CRC_DR.DR]] (`DR` `DR`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
