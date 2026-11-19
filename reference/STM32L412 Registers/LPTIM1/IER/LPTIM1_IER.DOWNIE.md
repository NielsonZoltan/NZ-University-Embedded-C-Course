---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 5435fd535170
---
# LPTIM1_IER.DOWNIE

**Direction change to down Interrupt Enable**

| | |
|---|---|
| Register | [[LPTIM1_IER]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_IER_DOWNIE`, `LPTIM_IER_DOWNIE_Msk`, `LPTIM_IER_DOWNIE_Pos` |

## In C
```c
LPTIM1->IER |= LPTIM_IER_DOWNIE;    // set
LPTIM1->IER &= ~LPTIM_IER_DOWNIE;   // clear
if (LPTIM1->IER & LPTIM_IER_DOWNIE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableIT_DOWN]], [[LL_LPTIM_EnableIT_DOWN]], [[LL_LPTIM_IsEnabledIT_DOWN]]

## Related
- [[LPTIM1_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
