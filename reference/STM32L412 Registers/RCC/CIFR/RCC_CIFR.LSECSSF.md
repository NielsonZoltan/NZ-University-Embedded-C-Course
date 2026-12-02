---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 5acfdb4cc19e
---
# RCC_CIFR.LSECSSF

**LSE Clock security system interrupt flag**

| | |
|---|---|
| Register | [[RCC_CIFR]] |
| Bits | `[9]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIFR_LSECSSF`, `RCC_CIFR_LSECSSF_Msk`, `RCC_CIFR_LSECSSF_Pos` |

## In C
```c
RCC->CIFR |= RCC_CIFR_LSECSSF;    // set
RCC->CIFR &= ~RCC_CIFR_LSECSSF;   // clear
if (RCC->CIFR & RCC_CIFR_LSECSSF) { }  // test
```

## Driver functions that use it
[[LL_RCC_IsActiveFlag_LSECSS]]

## Related
- [[RCC_CIFR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
