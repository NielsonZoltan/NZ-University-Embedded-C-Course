---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: fd5093f77473
---
# LPTIM1_IER.CMPMIE

**Compare match Interrupt Enable**

| | |
|---|---|
| Register | [[LPTIM1_IER]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_IER_CMPMIE`, `LPTIM_IER_CMPMIE_Msk`, `LPTIM_IER_CMPMIE_Pos` |

## In C
```c
LPTIM1->IER |= LPTIM_IER_CMPMIE;    // set
LPTIM1->IER &= ~LPTIM_IER_CMPMIE;   // clear
if (LPTIM1->IER & LPTIM_IER_CMPMIE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableIT_CMPM]], [[LL_LPTIM_EnableIT_CMPM]], [[LL_LPTIM_IsEnabledIT_CMPM]]

## Related
- [[LPTIM1_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
