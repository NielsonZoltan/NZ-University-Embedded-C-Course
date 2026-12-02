---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 8ba8a0abd86b
---
# RCC_CICR.HSERDYC

**HSE ready interrupt clear**

| | |
|---|---|
| Register | [[RCC_CICR]] |
| Bits | `[4]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CICR_HSERDYC`, `RCC_CICR_HSERDYC_Msk`, `RCC_CICR_HSERDYC_Pos` |

## In C
```c
RCC->CICR |= RCC_CICR_HSERDYC;    // set
RCC->CICR &= ~RCC_CICR_HSERDYC;   // clear
if (RCC->CICR & RCC_CICR_HSERDYC) { }  // test
```

## Driver functions that use it
[[LL_RCC_ClearFlag_HSERDY]]

## Related
- [[RCC_CICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
