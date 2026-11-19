---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: dafb3d8272b7
---
# RCC_CICR.CSSC

**Clock security system interrupt clear**

| | |
|---|---|
| Register | [[RCC_CICR]] |
| Bits | `[8]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CICR_CSSC`, `RCC_CICR_CSSC_Msk`, `RCC_CICR_CSSC_Pos` |

## In C
```c
RCC->CICR |= RCC_CICR_CSSC;    // set
RCC->CICR &= ~RCC_CICR_CSSC;   // clear
if (RCC->CICR & RCC_CICR_CSSC) { }  // test
```

## Driver functions that use it
[[LL_RCC_ClearFlag_HSECSS]]

## Related
- [[RCC_CICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
