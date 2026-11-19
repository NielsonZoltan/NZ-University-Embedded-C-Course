---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 0ac40a149260
---
# LPTIM1_ICR.UECF

**UECF**

| | |
|---|---|
| Register | [[LPTIM1_ICR]] |
| Bits | `[7]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ICR_UECF`, `LPTIM_ICR_UECF_Msk`, `LPTIM_ICR_UECF_Pos` |

## In C
```c
LPTIM1->ICR |= LPTIM_ICR_UECF;    // set
LPTIM1->ICR &= ~LPTIM_ICR_UECF;   // clear
if (LPTIM1->ICR & LPTIM_ICR_UECF) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_ClearFlag_UE]]

## Related
- [[LPTIM1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
