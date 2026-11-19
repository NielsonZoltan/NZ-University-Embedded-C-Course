---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 75c358beb39e
---
# LPTIM1_IER.UPIE

**Direction change to UP Interrupt Enable**

| | |
|---|---|
| Register | [[LPTIM1_IER]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_IER_UPIE`, `LPTIM_IER_UPIE_Msk`, `LPTIM_IER_UPIE_Pos` |

## In C
```c
LPTIM1->IER |= LPTIM_IER_UPIE;    // set
LPTIM1->IER &= ~LPTIM_IER_UPIE;   // clear
if (LPTIM1->IER & LPTIM_IER_UPIE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableIT_UP]], [[LL_LPTIM_EnableIT_UP]], [[LL_LPTIM_IsEnabledIT_UP]]

## Related
- [[LPTIM1_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
