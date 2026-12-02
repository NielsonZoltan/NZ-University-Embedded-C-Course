---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 3bd0d8f1b757
---
# RCC_CIFR.HSI48RDYF

**HSI48 ready interrupt flag**

| | |
|---|---|
| Register | [[RCC_CIFR]] |
| Bits | `[10]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIFR_HSI48RDYF`, `RCC_CIFR_HSI48RDYF_Msk`, `RCC_CIFR_HSI48RDYF_Pos` |

## In C
```c
RCC->CIFR |= RCC_CIFR_HSI48RDYF;    // set
RCC->CIFR &= ~RCC_CIFR_HSI48RDYF;   // clear
if (RCC->CIFR & RCC_CIFR_HSI48RDYF) { }  // test
```

## Related
- [[RCC_CIFR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
