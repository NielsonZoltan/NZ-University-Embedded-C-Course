---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 9cbe73053f29
---
# CRS_ICR.SYNCWARNC

**SYNC warning clear flag**

| | |
|---|---|
| Register | [[CRS_ICR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ICR_SYNCWARNC`, `CRS_ICR_SYNCWARNC_Msk`, `CRS_ICR_SYNCWARNC_Pos` |

## In C
```c
CRS->ICR |= CRS_ICR_SYNCWARNC;    // set
CRS->ICR &= ~CRS_ICR_SYNCWARNC;   // clear
if (CRS->ICR & CRS_ICR_SYNCWARNC) { }  // test
```

## Driver functions that use it
[[LL_CRS_ClearFlag_SYNCWARN]]

## Related
- [[CRS_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
