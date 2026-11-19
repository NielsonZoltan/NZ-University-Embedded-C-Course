---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 8bf829f96836
---
# CRS_ICR.ESYNCC

**Expected SYNC clear flag**

| | |
|---|---|
| Register | [[CRS_ICR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ICR_ESYNCC`, `CRS_ICR_ESYNCC_Msk`, `CRS_ICR_ESYNCC_Pos` |

## In C
```c
CRS->ICR |= CRS_ICR_ESYNCC;    // set
CRS->ICR &= ~CRS_ICR_ESYNCC;   // clear
if (CRS->ICR & CRS_ICR_ESYNCC) { }  // test
```

## Driver functions that use it
[[LL_CRS_ClearFlag_ESYNC]]

## Related
- [[CRS_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
