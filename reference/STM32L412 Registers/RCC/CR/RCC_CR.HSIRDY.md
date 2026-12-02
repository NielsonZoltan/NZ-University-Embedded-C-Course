---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 140cdaa8ea17
---
# RCC_CR.HSIRDY

**HSI clock ready flag**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[10]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_HSIRDY`, `RCC_CR_HSIRDY_Msk`, `RCC_CR_HSIRDY_Pos` |

## In C
```c
RCC->CR |= RCC_CR_HSIRDY;    // set
RCC->CR &= ~RCC_CR_HSIRDY;   // clear
if (RCC->CR & RCC_CR_HSIRDY) { }  // test
```

## Driver functions that use it
[[LL_RCC_HSI_IsReady]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
