---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 9d4a9ae2f634
---
# RCC_CR.MSIPLLEN

**MSI clock PLL enable**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_MSIPLLEN`, `RCC_CR_MSIPLLEN_Msk`, `RCC_CR_MSIPLLEN_Pos` |

## In C
```c
RCC->CR |= RCC_CR_MSIPLLEN;    // set
RCC->CR &= ~RCC_CR_MSIPLLEN;   // clear
if (RCC->CR & RCC_CR_MSIPLLEN) { }  // test
```

## Driver functions that use it
[[LL_RCC_MSI_DisablePLLMode]], [[LL_RCC_MSI_EnablePLLMode]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
