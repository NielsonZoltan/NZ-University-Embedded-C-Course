---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: b01e42512f0f
---
# RCC_CICR.HSI48RDYC

**HSI48 oscillator ready interrupt clear**

| | |
|---|---|
| Register | [[RCC_CICR]] |
| Bits | `[10]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CICR_HSI48RDYC`, `RCC_CICR_HSI48RDYC_Msk`, `RCC_CICR_HSI48RDYC_Pos` |

## In C
```c
RCC->CICR |= RCC_CICR_HSI48RDYC;    // set
RCC->CICR &= ~RCC_CICR_HSI48RDYC;   // clear
if (RCC->CICR & RCC_CICR_HSI48RDYC) { }  // test
```

## Driver functions that use it
[[LL_RCC_ClearFlag_HSI48RDY]]

## Related
- [[RCC_CICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
