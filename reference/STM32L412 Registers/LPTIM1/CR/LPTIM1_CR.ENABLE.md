---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: cc6c75d7f41d
---
# LPTIM1_CR.ENABLE

**LPTIM Enable**

| | |
|---|---|
| Register | [[LPTIM1_CR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CR_ENABLE`, `LPTIM_CR_ENABLE_Msk`, `LPTIM_CR_ENABLE_Pos` |

## In C
```c
LPTIM1->CR |= LPTIM_CR_ENABLE;    // set
LPTIM1->CR &= ~LPTIM_CR_ENABLE;   // clear
if (LPTIM1->CR & LPTIM_CR_ENABLE) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_Disable]], [[LL_LPTIM_Enable]], [[LL_LPTIM_IsEnabled]]

## Related
- [[LPTIM1_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
