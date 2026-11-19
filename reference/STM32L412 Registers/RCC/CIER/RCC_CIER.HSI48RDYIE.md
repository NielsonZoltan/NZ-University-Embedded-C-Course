---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 0ca775bc9a40
---
# RCC_CIER.HSI48RDYIE

**HSI48 ready interrupt enable**

| | |
|---|---|
| Register | [[RCC_CIER]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIER_HSI48RDYIE`, `RCC_CIER_HSI48RDYIE_Msk`, `RCC_CIER_HSI48RDYIE_Pos` |

## In C
```c
RCC->CIER |= RCC_CIER_HSI48RDYIE;    // set
RCC->CIER &= ~RCC_CIER_HSI48RDYIE;   // clear
if (RCC->CIER & RCC_CIER_HSI48RDYIE) { }  // test
```

## Driver functions that use it
[[LL_RCC_DisableIT_HSI48RDY]], [[LL_RCC_EnableIT_HSI48RDY]], [[LL_RCC_IsEnabledIT_HSI48RDY]]

## Related
- [[RCC_CIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
