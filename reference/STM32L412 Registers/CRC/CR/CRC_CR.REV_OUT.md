---
tags: [reference, bitfield, stm32l412, crc]
status: stub
gen: 069b809b8fc3
---
# CRC_CR.REV_OUT

**Reverse output data**

| | |
|---|---|
| Register | [[CRC_CR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRC_CR_REV_OUT`, `CRC_CR_REV_OUT_Msk`, `CRC_CR_REV_OUT_Pos` |

## In C
```c
CRC->CR |= CRC_CR_REV_OUT;    // set
CRC->CR &= ~CRC_CR_REV_OUT;   // clear
if (CRC->CR & CRC_CR_REV_OUT) { }  // test
```

## Driver functions that use it
[[LL_CRC_GetOutputDataReverseMode]], [[LL_CRC_SetOutputDataReverseMode]]

## Related
- [[CRC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
