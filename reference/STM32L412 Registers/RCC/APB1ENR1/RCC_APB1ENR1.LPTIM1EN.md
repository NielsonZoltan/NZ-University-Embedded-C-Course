---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: adc3a7aafbbc
---
# RCC_APB1ENR1.LPTIM1EN

**Low power timer 1 clock enable**

| | |
|---|---|
| Register | [[RCC_APB1ENR1]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1ENR1_LPTIM1EN`, `RCC_APB1ENR1_LPTIM1EN_Msk`, `RCC_APB1ENR1_LPTIM1EN_Pos` |

## In C
```c
RCC->APB1ENR1 |= RCC_APB1ENR1_LPTIM1EN;    // set
RCC->APB1ENR1 &= ~RCC_APB1ENR1_LPTIM1EN;   // clear
if (RCC->APB1ENR1 & RCC_APB1ENR1_LPTIM1EN) { }  // test
```

## Driver functions that use it
[[LL_APB1_GRP1_DisableClock]], [[LL_APB1_GRP1_EnableClock]], [[LL_APB1_GRP1_IsEnabledClock]]

## Related
- [[RCC_APB1ENR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
