---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 26f4e4b24576
---
# LPTIM1_IER.ARROKIE

**Autoreload register update OK Interrupt Enable**

| | |
|---|---|
| Register | [[LPTIM1_IER]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_IER_ARROKIE`, `LPTIM_IER_ARROKIE_Msk`, `LPTIM_IER_ARROKIE_Pos` |

## In C
```c
LPTIM1->IER |= LPTIM_IER_ARROKIE;    // set
LPTIM1->IER &= ~LPTIM_IER_ARROKIE;   // clear
if (LPTIM1->IER & LPTIM_IER_ARROKIE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableIT_ARROK]], [[LL_LPTIM_EnableIT_ARROK]], [[LL_LPTIM_IsEnabledIT_ARROK]]

## Related
- [[LPTIM1_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
