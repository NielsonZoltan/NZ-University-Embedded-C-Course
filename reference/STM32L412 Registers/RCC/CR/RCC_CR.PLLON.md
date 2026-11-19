---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: a5bba84b4fde
---
# RCC_CR.PLLON

**Main PLL enable**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_PLLON`, `RCC_CR_PLLON_Msk`, `RCC_CR_PLLON_Pos` |

## In C
```c
RCC->CR |= RCC_CR_PLLON;    // set
RCC->CR &= ~RCC_CR_PLLON;   // clear
if (RCC->CR & RCC_CR_PLLON) { }  // test
```

## Driver functions that use it
[[LL_RCC_PLL_Disable]], [[LL_RCC_PLL_Enable]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
