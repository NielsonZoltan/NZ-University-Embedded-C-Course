---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: d31198fc2fa1
---
# RCC_CR.HSEON

**HSE clock enable**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[16]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_HSEON`, `RCC_CR_HSEON_Msk`, `RCC_CR_HSEON_Pos` |

## In C
```c
RCC->CR |= RCC_CR_HSEON;    // set
RCC->CR &= ~RCC_CR_HSEON;   // clear
if (RCC->CR & RCC_CR_HSEON) { }  // test
```

## Driver functions that use it
[[LL_RCC_HSE_Disable]], [[LL_RCC_HSE_Enable]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
