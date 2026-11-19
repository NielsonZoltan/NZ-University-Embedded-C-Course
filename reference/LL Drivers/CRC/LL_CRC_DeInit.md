---
tags: [reference, function, ll, module-crc]
status: stub
gen: 8fc4b8528274
---
# LL_CRC_DeInit

**De-initialize CRC registers (Registers restored to their default values).**

```c
ErrorStatus LL_CRC_DeInit(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: CRC registers are de-initialized - ERROR: CRC registers are not de-initialized

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.c`
