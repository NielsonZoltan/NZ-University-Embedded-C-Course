---
tags: [reference, bitfield, stm32l412, crc]
status: stub
gen: 137021fe0bc3
---
# CRC_CR.POLYSIZE

**Polynomial size**

| | |
|---|---|
| Register | [[CRC_CR]] |
| Bits | `[4:3]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRC_CR_POLYSIZE`, `CRC_CR_POLYSIZE_Msk`, `CRC_CR_POLYSIZE_Pos` |

## In C
```c
uint32_t v = (CRC->CR & CRC_CR_POLYSIZE_Msk) >> CRC_CR_POLYSIZE_Pos;  // read
CRC->CR = (CRC->CR & ~CRC_CR_POLYSIZE_Msk) | (new_value << CRC_CR_POLYSIZE_Pos);  // write
```

## Driver functions that use it
[[LL_CRC_GetPolynomialSize]], [[LL_CRC_SetPolynomialSize]]

## Related
- [[CRC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
