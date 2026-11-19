---
tags: [reference, function, ll, module-crc]
status: stub
gen: 96274bb1a7d7
---
# LL_CRC_GetInputDataReverseMode

**Return type of reversal for input data bit order**

```c
uint32_t LL_CRC_GetInputDataReverseMode(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
Returned value can be one of the following values:

## Registers it touches
- [[CRC_CR.REV_IN]] (`CR` `REV_IN`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
