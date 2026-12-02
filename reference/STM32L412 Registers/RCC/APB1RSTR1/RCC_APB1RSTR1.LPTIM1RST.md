---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: b0444353751e
---
# RCC_APB1RSTR1.LPTIM1RST

**Low Power Timer 1 reset**

| | |
|---|---|
| Register | [[RCC_APB1RSTR1]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1RSTR1_LPTIM1RST`, `RCC_APB1RSTR1_LPTIM1RST_Msk`, `RCC_APB1RSTR1_LPTIM1RST_Pos` |

## In C
```c
RCC->APB1RSTR1 |= RCC_APB1RSTR1_LPTIM1RST;    // set
RCC->APB1RSTR1 &= ~RCC_APB1RSTR1_LPTIM1RST;   // clear
if (RCC->APB1RSTR1 & RCC_APB1RSTR1_LPTIM1RST) { }  // test
```

## Driver functions that use it
[[LL_APB1_GRP1_ForceReset]], [[LL_APB1_GRP1_ReleaseReset]]

## Related
- [[RCC_APB1RSTR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
