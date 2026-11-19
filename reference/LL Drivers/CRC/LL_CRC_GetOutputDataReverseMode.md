---
tags: [reference, function, ll, module-crc]
status: stub
gen: 5146ae369dc6
---
# LL_CRC_GetOutputDataReverseMode

**Return type of reversal of the bit order of the Output data**

```c
uint32_t LL_CRC_GetOutputDataReverseMode(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[CRC_CR.REV_OUT]] (`CR` `REV_OUT`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
