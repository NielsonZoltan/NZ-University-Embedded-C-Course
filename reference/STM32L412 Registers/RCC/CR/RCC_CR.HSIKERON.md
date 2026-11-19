---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 31f2bd155816
---
# RCC_CR.HSIKERON

**HSI always enable for peripheral kernels**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_HSIKERON`, `RCC_CR_HSIKERON_Msk`, `RCC_CR_HSIKERON_Pos` |

## In C
```c
RCC->CR |= RCC_CR_HSIKERON;    // set
RCC->CR &= ~RCC_CR_HSIKERON;   // clear
if (RCC->CR & RCC_CR_HSIKERON) { }  // test
```

## Driver functions that use it
[[LL_RCC_HSI_DisableInStopMode]], [[LL_RCC_HSI_EnableInStopMode]], [[LL_RCC_HSI_IsEnabledInStopMode]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
