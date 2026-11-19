---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 93c97ed09845
---
# RCC_APB1SMENR2.LPTIM2SMEN

**LPTIM2SMEN**

| | |
|---|---|
| Register | [[RCC_APB1SMENR2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_APB1SMENR2_LPTIM2SMEN`, `RCC_APB1SMENR2_LPTIM2SMEN_Msk`, `RCC_APB1SMENR2_LPTIM2SMEN_Pos` |

## In C
```c
RCC->APB1SMENR2 |= RCC_APB1SMENR2_LPTIM2SMEN;    // set
RCC->APB1SMENR2 &= ~RCC_APB1SMENR2_LPTIM2SMEN;   // clear
if (RCC->APB1SMENR2 & RCC_APB1SMENR2_LPTIM2SMEN) { }  // test
```

## Driver functions that use it
[[LL_APB1_GRP2_DisableClockStopSleep]], [[LL_APB1_GRP2_EnableClockStopSleep]]

## Related
- [[RCC_APB1SMENR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
