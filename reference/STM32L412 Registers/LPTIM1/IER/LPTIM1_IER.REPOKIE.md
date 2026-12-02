---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: c84cee135b5c
---
# LPTIM1_IER.REPOKIE

**REPOKIE**

| | |
|---|---|
| Register | [[LPTIM1_IER]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_IER_REPOKIE`, `LPTIM_IER_REPOKIE_Msk`, `LPTIM_IER_REPOKIE_Pos` |

## In C
```c
LPTIM1->IER |= LPTIM_IER_REPOKIE;    // set
LPTIM1->IER &= ~LPTIM_IER_REPOKIE;   // clear
if (LPTIM1->IER & LPTIM_IER_REPOKIE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableIT_REPOK]], [[LL_LPTIM_EnableIT_REPOK]], [[LL_LPTIM_IsEnabledIT_REPOK]]

## Related
- [[LPTIM1_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
