---
tags: [reference, function, ll, module-crc]
status: stub
gen: 033ca24136ac
---
# LL_CRC_Read_IDR

**Return data stored in the Independent Data(IDR) register.**

```c
uint32_t LL_CRC_Read_IDR(const CRC_TypeDef *CRCx);
```

## Parameters
- `CRCx`: CRC Instance

## Returns
Value stored in CRC_IDR register

## Notes from ST
- This register can be used as a temporary storage location.
- Refer to the Reference Manual to get the authorized data length in bits.

## Registers it touches
- [[CRC_IDR.IDR]] (`IDR` `IDR`)

## Related
- [[LL CRC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_crc.h`
