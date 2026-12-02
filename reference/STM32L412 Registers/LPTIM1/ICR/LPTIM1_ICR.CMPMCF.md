---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: d1d0fd5f5e0d
---
# LPTIM1_ICR.CMPMCF

**compare match Clear Flag**

| | |
|---|---|
| Register | [[LPTIM1_ICR]] |
| Bits | `[0]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_ICR_CMPMCF`, `LPTIM_ICR_CMPMCF_Msk`, `LPTIM_ICR_CMPMCF_Pos` |

## In C
```c
LPTIM1->ICR |= LPTIM_ICR_CMPMCF;    // set
LPTIM1->ICR &= ~LPTIM_ICR_CMPMCF;   // clear
if (LPTIM1->ICR & LPTIM_ICR_CMPMCF) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_ClearFlag_CMPM]]

## Related
- [[LPTIM1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
