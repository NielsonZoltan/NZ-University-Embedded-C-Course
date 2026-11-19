---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: d1481a3c10ce
---
# LPTIM1_IER.ARRMIE

**Autoreload match Interrupt Enable**

| | |
|---|---|
| Register | [[LPTIM1_IER]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_IER_ARRMIE`, `LPTIM_IER_ARRMIE_Msk`, `LPTIM_IER_ARRMIE_Pos` |

## In C
```c
LPTIM1->IER |= LPTIM_IER_ARRMIE;    // set
LPTIM1->IER &= ~LPTIM_IER_ARRMIE;   // clear
if (LPTIM1->IER & LPTIM_IER_ARRMIE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableIT_ARRM]], [[LL_LPTIM_EnableIT_ARRM]], [[LL_LPTIM_IsEnabledIT_ARRM]]

## Related
- [[LPTIM1_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
