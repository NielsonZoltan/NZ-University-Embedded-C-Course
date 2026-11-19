---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: a7fad151096c
---
# CRS_CR.SWSYNC

**Generate software SYNC event**

| | |
|---|---|
| Register | [[CRS_CR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_CR_SWSYNC`, `CRS_CR_SWSYNC_Msk`, `CRS_CR_SWSYNC_Pos` |

## In C
```c
CRS->CR |= CRS_CR_SWSYNC;    // set
CRS->CR &= ~CRS_CR_SWSYNC;   // clear
if (CRS->CR & CRS_CR_SWSYNC) { }  // test
```

## Driver functions that use it
[[LL_CRS_GenerateEvent_SWSYNC]]

## Related
- [[CRS_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
