---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 6e17c79f574c
---
# CRS_ISR.TRIMOVF

**Trimming overflow or underflow**

| | |
|---|---|
| Register | [[CRS_ISR]] |
| Bits | `[10]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_ISR_TRIMOVF`, `CRS_ISR_TRIMOVF_Msk`, `CRS_ISR_TRIMOVF_Pos` |

## In C
```c
CRS->ISR |= CRS_ISR_TRIMOVF;    // set
CRS->ISR &= ~CRS_ISR_TRIMOVF;   // clear
if (CRS->ISR & CRS_ISR_TRIMOVF) { }  // test
```

## Driver functions that use it
[[LL_CRS_IsActiveFlag_TRIMOVF]]

## Related
- [[CRS_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
