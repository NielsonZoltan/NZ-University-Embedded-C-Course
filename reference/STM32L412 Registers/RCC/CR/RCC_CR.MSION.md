---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 9138161839f5
---
# RCC_CR.MSION

**MSI clock enable**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_MSION`, `RCC_CR_MSION_Msk`, `RCC_CR_MSION_Pos` |

## In C
```c
RCC->CR |= RCC_CR_MSION;    // set
RCC->CR &= ~RCC_CR_MSION;   // clear
if (RCC->CR & RCC_CR_MSION) { }  // test
```

## Driver functions that use it
[[LL_RCC_MSI_Disable]], [[LL_RCC_MSI_Enable]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
