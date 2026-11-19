---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 2cb9571a427c
---
# RCC_CICR.LSERDYC

**LSE ready interrupt clear**

| | |
|---|---|
| Register | [[RCC_CICR]] |
| Bits | `[1]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CICR_LSERDYC`, `RCC_CICR_LSERDYC_Msk`, `RCC_CICR_LSERDYC_Pos` |

## In C
```c
RCC->CICR |= RCC_CICR_LSERDYC;    // set
RCC->CICR &= ~RCC_CICR_LSERDYC;   // clear
if (RCC->CICR & RCC_CICR_LSERDYC) { }  // test
```

## Driver functions that use it
[[LL_RCC_ClearFlag_LSERDY]]

## Related
- [[RCC_CICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
