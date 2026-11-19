---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 9387167fc107
---
# RCC_CICR.HSIRDYC

**HSI ready interrupt clear**

| | |
|---|---|
| Register | [[RCC_CICR]] |
| Bits | `[3]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CICR_HSIRDYC`, `RCC_CICR_HSIRDYC_Msk`, `RCC_CICR_HSIRDYC_Pos` |

## In C
```c
RCC->CICR |= RCC_CICR_HSIRDYC;    // set
RCC->CICR &= ~RCC_CICR_HSIRDYC;   // clear
if (RCC->CICR & RCC_CICR_HSIRDYC) { }  // test
```

## Driver functions that use it
[[LL_RCC_ClearFlag_HSIRDY]]

## Related
- [[RCC_CICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
