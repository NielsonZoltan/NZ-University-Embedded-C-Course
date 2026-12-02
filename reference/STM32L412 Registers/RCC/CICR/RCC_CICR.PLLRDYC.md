---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 74c92904cc15
---
# RCC_CICR.PLLRDYC

**PLL ready interrupt clear**

| | |
|---|---|
| Register | [[RCC_CICR]] |
| Bits | `[5]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CICR_PLLRDYC`, `RCC_CICR_PLLRDYC_Msk`, `RCC_CICR_PLLRDYC_Pos` |

## In C
```c
RCC->CICR |= RCC_CICR_PLLRDYC;    // set
RCC->CICR &= ~RCC_CICR_PLLRDYC;   // clear
if (RCC->CICR & RCC_CICR_PLLRDYC) { }  // test
```

## Driver functions that use it
[[LL_RCC_ClearFlag_PLLRDY]]

## Related
- [[RCC_CICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
