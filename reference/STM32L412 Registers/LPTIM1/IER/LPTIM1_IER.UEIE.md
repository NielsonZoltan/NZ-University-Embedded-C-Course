---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 76897cc8424e
---
# LPTIM1_IER.UEIE

**UEIE**

| | |
|---|---|
| Register | [[LPTIM1_IER]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_IER_UEIE`, `LPTIM_IER_UEIE_Msk`, `LPTIM_IER_UEIE_Pos` |

## In C
```c
LPTIM1->IER |= LPTIM_IER_UEIE;    // set
LPTIM1->IER &= ~LPTIM_IER_UEIE;   // clear
if (LPTIM1->IER & LPTIM_IER_UEIE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableIT_UE]], [[LL_LPTIM_EnableIT_UE]], [[LL_LPTIM_IsEnabledIT_UE]]

## Related
- [[LPTIM1_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
