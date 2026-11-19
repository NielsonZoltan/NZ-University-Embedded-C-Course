---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 485cb0b9d2e1
---
# RCC_CR.CSSON

**Clock security system enable**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[19]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_CSSON`, `RCC_CR_CSSON_Msk`, `RCC_CR_CSSON_Pos` |

## In C
```c
RCC->CR |= RCC_CR_CSSON;    // set
RCC->CR &= ~RCC_CR_CSSON;   // clear
if (RCC->CR & RCC_CR_CSSON) { }  // test
```

## Driver functions that use it
[[LL_RCC_HSE_EnableCSS]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
