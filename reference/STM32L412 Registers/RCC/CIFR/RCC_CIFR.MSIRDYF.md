---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: a7b3b6240390
---
# RCC_CIFR.MSIRDYF

**MSI ready interrupt flag**

| | |
|---|---|
| Register | [[RCC_CIFR]] |
| Bits | `[2]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIFR_MSIRDYF`, `RCC_CIFR_MSIRDYF_Msk`, `RCC_CIFR_MSIRDYF_Pos` |

## In C
```c
RCC->CIFR |= RCC_CIFR_MSIRDYF;    // set
RCC->CIFR &= ~RCC_CIFR_MSIRDYF;   // clear
if (RCC->CIFR & RCC_CIFR_MSIRDYF) { }  // test
```

## Driver functions that use it
[[LL_RCC_IsActiveFlag_MSIRDY]]

## Related
- [[RCC_CIFR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
