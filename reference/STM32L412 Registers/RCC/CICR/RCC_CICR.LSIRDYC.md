---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 2601443420e7
---
# RCC_CICR.LSIRDYC

**LSI ready interrupt clear**

| | |
|---|---|
| Register | [[RCC_CICR]] |
| Bits | `[0]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CICR_LSIRDYC`, `RCC_CICR_LSIRDYC_Msk`, `RCC_CICR_LSIRDYC_Pos` |

## In C
```c
RCC->CICR |= RCC_CICR_LSIRDYC;    // set
RCC->CICR &= ~RCC_CICR_LSIRDYC;   // clear
if (RCC->CICR & RCC_CICR_LSIRDYC) { }  // test
```

## Driver functions that use it
[[LL_RCC_ClearFlag_LSIRDY]]

## Related
- [[RCC_CICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
