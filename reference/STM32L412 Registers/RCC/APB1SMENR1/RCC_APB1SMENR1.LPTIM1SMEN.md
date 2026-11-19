---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 0357764cfd6e
---
# RCC_APB1SMENR1.LPTIM1SMEN

**Low power timer 1 clocks enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_APB1SMENR1]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_APB1SMENR1_LPTIM1SMEN`, `RCC_APB1SMENR1_LPTIM1SMEN_Msk`, `RCC_APB1SMENR1_LPTIM1SMEN_Pos` |

## In C
```c
RCC->APB1SMENR1 |= RCC_APB1SMENR1_LPTIM1SMEN;    // set
RCC->APB1SMENR1 &= ~RCC_APB1SMENR1_LPTIM1SMEN;   // clear
if (RCC->APB1SMENR1 & RCC_APB1SMENR1_LPTIM1SMEN) { }  // test
```

## Driver functions that use it
[[LL_APB1_GRP1_DisableClockStopSleep]], [[LL_APB1_GRP1_EnableClockStopSleep]]

## Related
- [[RCC_APB1SMENR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
