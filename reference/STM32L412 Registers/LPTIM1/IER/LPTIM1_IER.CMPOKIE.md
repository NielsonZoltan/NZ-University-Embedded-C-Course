---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 745e393b949b
---
# LPTIM1_IER.CMPOKIE

**Compare register update OK Interrupt Enable**

| | |
|---|---|
| Register | [[LPTIM1_IER]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_IER_CMPOKIE`, `LPTIM_IER_CMPOKIE_Msk`, `LPTIM_IER_CMPOKIE_Pos` |

## In C
```c
LPTIM1->IER |= LPTIM_IER_CMPOKIE;    // set
LPTIM1->IER &= ~LPTIM_IER_CMPOKIE;   // clear
if (LPTIM1->IER & LPTIM_IER_CMPOKIE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableIT_CMPOK]], [[LL_LPTIM_EnableIT_CMPOK]], [[LL_LPTIM_IsEnabledIT_CMPOK]]

## Related
- [[LPTIM1_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
