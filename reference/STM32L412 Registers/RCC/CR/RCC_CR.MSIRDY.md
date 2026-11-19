---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 716a7e9a7897
---
# RCC_CR.MSIRDY

**MSI clock ready flag**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_MSIRDY`, `RCC_CR_MSIRDY_Msk`, `RCC_CR_MSIRDY_Pos` |

## In C
```c
RCC->CR |= RCC_CR_MSIRDY;    // set
RCC->CR &= ~RCC_CR_MSIRDY;   // clear
if (RCC->CR & RCC_CR_MSIRDY) { }  // test
```

## Driver functions that use it
[[LL_RCC_MSI_IsReady]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
