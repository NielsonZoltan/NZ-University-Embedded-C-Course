---
tags: [reference, bitfield, stm32l412, crc]
status: stub
gen: 3fe5ddfc533e
---
# CRC_DR.DR

**Data register bits**

| | |
|---|---|
| Register | [[CRC_DR]] |
| Bits | `[31:0]` (32 bits) |
| Access | read-write |
| Reset value | `4294967295` (`0xFFFFFFFF`) |
| CMSIS macros | `CRC_DR_DR`, `CRC_DR_DR_Msk`, `CRC_DR_DR_Pos` |

## In C
```c
uint32_t v = (CRC->DR & CRC_DR_DR_Msk) >> CRC_DR_DR_Pos;  // read
CRC->DR = (CRC->DR & ~CRC_DR_DR_Msk) | (new_value << CRC_DR_DR_Pos);  // write
```

## Driver functions that use it
[[LL_CRC_FeedData16]], [[LL_CRC_FeedData32]], [[LL_CRC_FeedData8]], [[LL_CRC_ReadData16]], [[LL_CRC_ReadData32]], [[LL_CRC_ReadData7]], [[LL_CRC_ReadData8]]

## Related
- [[CRC_DR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
