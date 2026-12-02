---
tags: [reference, bitfield, stm32l412, crc]
status: stub
gen: d3827f4b964f
---
# CRC_IDR.IDR

**General-purpose 8-bit data register bits**

| | |
|---|---|
| Register | [[CRC_IDR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRC_IDR_IDR`, `CRC_IDR_IDR_Msk`, `CRC_IDR_IDR_Pos` |

## In C
```c
uint32_t v = (CRC->IDR & CRC_IDR_IDR_Msk) >> CRC_IDR_IDR_Pos;  // read
CRC->IDR = (CRC->IDR & ~CRC_IDR_IDR_Msk) | (new_value << CRC_IDR_IDR_Pos);  // write
```

## Driver functions that use it
[[LL_CRC_Read_IDR]], [[LL_CRC_Write_IDR]]

## Related
- [[CRC_IDR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
