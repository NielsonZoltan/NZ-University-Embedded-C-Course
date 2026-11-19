---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 8436ba7c8ccb
---
# LPTIM1_IER.EXTTRIGIE

**External trigger valid edge Interrupt Enable**

| | |
|---|---|
| Register | [[LPTIM1_IER]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_IER_EXTTRIGIE`, `LPTIM_IER_EXTTRIGIE_Msk`, `LPTIM_IER_EXTTRIGIE_Pos` |

## In C
```c
LPTIM1->IER |= LPTIM_IER_EXTTRIGIE;    // set
LPTIM1->IER &= ~LPTIM_IER_EXTTRIGIE;   // clear
if (LPTIM1->IER & LPTIM_IER_EXTTRIGIE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableIT_EXTTRIG]], [[LL_LPTIM_EnableIT_EXTTRIG]], [[LL_LPTIM_IsEnabledIT_EXTTRIG]]

## Related
- [[LPTIM1_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
