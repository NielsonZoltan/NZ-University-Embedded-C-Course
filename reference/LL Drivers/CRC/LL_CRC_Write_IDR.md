---
tags: [reference, function, ll, module-crc]
status: stub
gen: 53fc0591e62b
---
# LL_CRC_Write_IDR

**Store data in the Independent Data(IDR) register.**

```c
void LL_CRC_Write_IDR(CRC_TypeDef *CRCx, uint32_t InData);
```

## Parameters
- `CRCx`: CRC Instance
- `InData`: value to be stored in CRC_IDR register

## Returns
None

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
