---
tags: [reference, function, ll, module-crc]
status: stub
gen: b889b431f996
---
# LL_CRC_SetInputDataReverseMode

**Configure the reversal of the bit order of the input data**

```c
void LL_CRC_SetInputDataReverseMode(CRC_TypeDef *CRCx, uint32_t ReverseMode);
```

## Parameters
- `CRCx`: CRC Instance
- `ReverseMode`: This parameter can be one of the following values: LL_CRC_INDATA_REVERSE_NONE LL_CRC_INDATA_REVERSE_BYTE LL_CRC_INDATA_REVERSE_HALFWORD LL_CRC_INDATA_REVERSE_WORD

## Returns
None

## Registers it touches
- [[CRC_CR.REV_IN]] (`CR` `REV_IN`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
