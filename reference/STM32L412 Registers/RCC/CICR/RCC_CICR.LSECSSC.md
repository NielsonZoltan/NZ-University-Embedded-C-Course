---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 32928203ec63
---
# RCC_CICR.LSECSSC

**LSE Clock security system interrupt clear**

| | |
|---|---|
| Register | [[RCC_CICR]] |
| Bits | `[9]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CICR_LSECSSC`, `RCC_CICR_LSECSSC_Msk`, `RCC_CICR_LSECSSC_Pos` |

## In C
```c
RCC->CICR |= RCC_CICR_LSECSSC;    // set
RCC->CICR &= ~RCC_CICR_LSECSSC;   // clear
if (RCC->CICR & RCC_CICR_LSECSSC) { }  // test
```

## Driver functions that use it
[[LL_RCC_ClearFlag_LSECSS]]

## Related
- [[RCC_CICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
