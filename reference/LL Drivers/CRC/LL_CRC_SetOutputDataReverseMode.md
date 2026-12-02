---
tags: [reference, function, ll, module-crc]
status: stub
gen: 1be5f8c98e2f
---
# LL_CRC_SetOutputDataReverseMode

**Configure the reversal of the bit order of the Output data**

```c
void LL_CRC_SetOutputDataReverseMode(CRC_TypeDef *CRCx, uint32_t ReverseMode);
```

## Parameters
- `CRCx`: CRC Instance
- `ReverseMode`: This parameter can be one of the following values: LL_CRC_OUTDATA_REVERSE_NONE LL_CRC_OUTDATA_REVERSE_BIT

## Returns
None

## Registers it touches
- [[CRC_CR.REV_OUT]] (`CR` `REV_OUT`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
