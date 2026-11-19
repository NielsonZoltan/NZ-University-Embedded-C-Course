---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 47ab25c6e137
---
# CRS_ICR.ERRC

**Error clear flag**

| | |
|---|---|
| Register | [[CRS_ICR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ICR_ERRC`, `CRS_ICR_ERRC_Msk`, `CRS_ICR_ERRC_Pos` |

## In C
```c
CRS->ICR |= CRS_ICR_ERRC;    // set
CRS->ICR &= ~CRS_ICR_ERRC;   // clear
if (CRS->ICR & CRS_ICR_ERRC) { }  // test
```

## Driver functions that use it
[[LL_CRS_ClearFlag_ERR]]

## Related
- [[CRS_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
