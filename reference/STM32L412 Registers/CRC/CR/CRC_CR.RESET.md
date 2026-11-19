---
tags: [reference, bitfield, stm32l412, crc]
status: stub
gen: a851476f29bb
---
# CRC_CR.RESET

**RESET bit**

| | |
|---|---|
| Register | [[CRC_CR]] |
| Bits | `[0]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRC_CR_RESET`, `CRC_CR_RESET_Msk`, `CRC_CR_RESET_Pos` |

## In C
```c
CRC->CR |= CRC_CR_RESET;    // set
CRC->CR &= ~CRC_CR_RESET;   // clear
if (CRC->CR & CRC_CR_RESET) { }  // test
```

## Driver functions that use it
[[LL_CRC_ResetCRCCalculationUnit]]

## Related
- [[CRC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
