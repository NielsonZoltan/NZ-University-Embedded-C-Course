---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 2b8edda9e1de
---
# CRS_ISR.FEDIR

**Frequency error direction**

| | |
|---|---|
| Register | [[CRS_ISR]] |
| Bits | `[15]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ISR_FEDIR`, `CRS_ISR_FEDIR_Msk`, `CRS_ISR_FEDIR_Pos` |

## In C
```c
CRS->ISR |= CRS_ISR_FEDIR;    // set
CRS->ISR &= ~CRS_ISR_FEDIR;   // clear
if (CRS->ISR & CRS_ISR_FEDIR) { }  // test
```

## Driver functions that use it
[[LL_CRS_GetFreqErrorDirection]]

## Related
- [[CRS_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
