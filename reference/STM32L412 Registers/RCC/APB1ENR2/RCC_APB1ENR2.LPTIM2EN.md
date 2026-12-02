---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 160dc5c2820a
---
# RCC_APB1ENR2.LPTIM2EN

**LPTIM2EN**

| | |
|---|---|
| Register | [[RCC_APB1ENR2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1ENR2_LPTIM2EN`, `RCC_APB1ENR2_LPTIM2EN_Msk`, `RCC_APB1ENR2_LPTIM2EN_Pos` |

## In C
```c
RCC->APB1ENR2 |= RCC_APB1ENR2_LPTIM2EN;    // set
RCC->APB1ENR2 &= ~RCC_APB1ENR2_LPTIM2EN;   // clear
if (RCC->APB1ENR2 & RCC_APB1ENR2_LPTIM2EN) { }  // test
```

## Driver functions that use it
[[LL_APB1_GRP2_DisableClock]], [[LL_APB1_GRP2_EnableClock]], [[LL_APB1_GRP2_IsEnabledClock]]

## Related
- [[RCC_APB1ENR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
